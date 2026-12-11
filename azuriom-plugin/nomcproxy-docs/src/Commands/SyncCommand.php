<?php

namespace Azuriom\Plugin\NomcproxyDocs\Commands;

use Azuriom\Models\Page;
use Azuriom\Models\Setting;
use Illuminate\Console\Command;
use Illuminate\Support\Facades\File;
use Illuminate\Support\Str;
use Symfony\Component\Process\Process;

class SyncCommand extends Command
{
    protected $signature = 'nomcproxy-docs:sync
                            {--dry-run : Show what would be synced without writing}';

    protected $description = 'Clone or pull nomcproxy and sync public/ markdown into Azuriom pages';

    public const REPO_URL = 'https://github.com/Hierosoft/nomcproxy.git';

    public const INDEX_MARKER = '<!-- nomcproxy-docs-index -->';

    /**
     * Absolute path the plugin owns for the checkout.
     */
    public static function repoPath(): string
    {
        return storage_path('app/nomcproxy-docs');
    }

    public function handle(): int
    {
        try {
            $result = self::runSync($this->option('dry-run'));
            $this->info("Synced {$result['synced']}, skipped {$result['skipped']} unchanged.");

            return self::SUCCESS;
        } catch (\Throwable $e) {
            $this->error($e->getMessage());

            return self::FAILURE;
        }
    }

    /**
     * Clone if needed, pull, and sync. Returns counts.
     *
     * @return array{synced: int, skipped: int}
     */
    public static function runSync(bool $dryRun = false): array
    {
        $repoPath = self::repoPath();

        if (! is_dir($repoPath.'/.git')) {
            File::ensureDirectoryExists(dirname($repoPath));
            $process = new Process([
                'git', 'clone', '--depth', '1', self::REPO_URL, $repoPath,
            ]);
            $process->setTimeout(180);
            $process->mustRun();
        } else {
            $process = new Process(['git', '-C', $repoPath, 'pull', '--ff-only']);
            $process->setTimeout(120);
            $process->mustRun();
        }

        $publicPath = $repoPath.'/public';
        if (! is_dir($publicPath)) {
            throw new \RuntimeException("public/ not found at {$publicPath}");
        }

        // Build slug map first so we can rewrite links
        $slugMap = [];
        foreach (File::allFiles($publicPath) as $file) {
            if ($file->getExtension() !== 'md') {
                continue;
            }
            $relative = $file->getRelativePathname();
            $slugMap[$relative] = self::slugFromPath($relative);
        }

        $synced = 0;
        $skipped = 0;

        foreach (File::allFiles($publicPath) as $file) {
            if ($file->getExtension() !== 'md') {
                continue;
            }

            $relative = $file->getRelativePathname();
            $slug = $slugMap[$relative];
            $raw = File::get($file->getPathname());
            $markdown = self::rewriteLinks($raw, $relative, $slugMap);
            $title = self::titleFromContent($markdown, $slug);
            $html = self::markdownToHtml($markdown);
            // Azuriom renders the page title as an h1 above the card;
            // drop the first heading so it is not duplicated inside.
            $html = self::stripFirstHeading($html);
            $html = self::styleTables($html);
            $content = self::addHeadingAnchors($html);
            $content = self::cssLink().$content;

            $existing = Page::where('slug', $slug)->first();

            if ($existing
                && $existing->content === $content
                && $existing->title === $title
            ) {
                $skipped++;
                continue;
            }

            if (! $dryRun) {
                Page::updateOrCreate(
                    ['slug' => $slug],
                    [
                        'title' => $title,
                        'content' => $content,
                        'description' => Str::limit(strip_tags($content), 160),
                        'is_enabled' => true,
                    ]
                );
            }

            $synced++;
        }

        return ['synced' => $synced, 'skipped' => $skipped];
    }

    /**
     * Set the Azuriom home_message to the index page content (idempotent).
     */
    public static function replaceHome(): void
    {
        $index = Page::where('slug', 'index')->first();
        if (! $index) {
            throw new \RuntimeException('Index page not found. Sync first.');
        }

        Setting::updateSettings('home_message', $index->content);
    }

    /**
     * Append the index content as a marked block to home_message if not already present.
     */
    public static function addToHome(): void
    {
        $index = Page::where('slug', 'index')->first();
        if (! $index) {
            throw new \RuntimeException('Index page not found. Sync first.');
        }

        $current = setting('home_message', '');
        if (str_contains($current, self::INDEX_MARKER)) {
            return; // already present
        }

        $block = "\n\n".self::INDEX_MARKER."\n".$index->content."\n".self::INDEX_MARKER;
        Setting::updateSettings(
            'home_message',
            trim($current).$block
        );
    }

    /**
     * Convert Markdown to HTML with cmark-gfm (GitHub-flavored options).
     */
    protected static function markdownToHtml(string $markdown): string
    {
        $binary = trim((string) shell_exec('command -v cmark-gfm 2>/dev/null'));
        if ($binary === '') {
            throw new \RuntimeException(
                'cmark-gfm is not installed. Install it on the server before syncing.'
            );
        }

        $tmp = tempnam(sys_get_temp_dir(), 'nomcproxy-md-');
        if ($tmp === false) {
            throw new \RuntimeException('Could not create temporary file for Markdown.');
        }

        try {
            File::put($tmp, $markdown);

            $process = new Process([
                $binary,
                $tmp,
                '--unsafe',
                '--validate-utf8',
                '--strikethrough-double-tilde',
                '--nobreaks',
                '-e', 'autolink',
                '-e', 'footnotes',
                '-e', 'strikethrough',
                '-e', 'table',
                '-e', 'tasklist',
            ]);
            $process->setTimeout(60);
            $process->mustRun();

            return $process->getOutput();
        } finally {
            if (is_file($tmp)) {
                unlink($tmp);
            }
        }
    }

    /**
     * Remove the first heading from converted HTML.
     *
     * Azuriom page views render the title as an h1 above the content card,
     * so leaving the source heading in the body duplicates it.
     */
    protected static function stripFirstHeading(string $html): string
    {
        return preg_replace(
            '/^\s*<h[1-6](\s[^>]*)?>.*?<\/h[1-6]>\s*/is',
            '',
            $html,
            1
        ) ?? $html;
    }

    /**
     * Stylesheet link for recipe grids and table fixes.
     *
     * Served by Azuriom's plugin asset symlink, created when the plugin
     * is enabled: public/assets/plugins/nomcproxy-docs -> plugin assets/.
     */
    protected static function cssLink(): string
    {
        return '<link rel="stylesheet" href="/assets/plugins/nomcproxy-docs/css/docs.css">'."\n";
    }

    /**
     * Add Bootstrap 5 table classes to data tables.
     *
     * Recipe grids already carry mc-recipe and are left alone.
     * Azuriom ships Bootstrap 5, so these classes get borders and top alignment.
     */
    protected static function styleTables(string $html): string
    {
        return preg_replace_callback(
            '/<table(\s[^>]*)?>/i',
            function (array $matches): string {
                $attrs = $matches[1] ?? '';
                if (str_contains($attrs, 'mc-recipe')) {
                    return $matches[0];
                }
                if (preg_match('/class="([^"]*)"/', $attrs, $class)) {
                    $classes = trim($class[1].' table table-bordered table-sm align-top');
                    $attrs = preg_replace('/class="[^"]*"/', 'class="'.$classes.'"', $attrs);

                    return '<table'.$attrs.'>';
                }

                return '<table class="table table-bordered table-sm align-top"'.$attrs.'>';
            },
            $html
        ) ?? $html;
    }

    /**
     * Wrap each heading with a named anchor, matching GitHub's post-processing.
     *
     * Example: <h2>Server Info</h2> becomes
     * <a name="server-info"><h2>Server Info</h2></a>
     */
    protected static function addHeadingAnchors(string $html): string
    {
        return preg_replace_callback(
            '/<(h[1-6])(\s[^>]*)?>(.*?)<\/\1>/is',
            function (array $matches): string {
                $tag = $matches[1];
                $attrs = $matches[2] ?? '';
                $inner = $matches[3];
                $text = trim(html_entity_decode(strip_tags($inner), ENT_QUOTES | ENT_HTML5));
                $name = Str::slug($text);
                if ($name === '') {
                    return $matches[0];
                }

                return '<a name="'.$name.'"><'.$tag.$attrs.'>'.$inner.'</'.$tag.'></a>';
            },
            $html
        );
    }

    protected static function slugFromPath(string $relative): string
    {
        $slug = preg_replace('/\.md$/', '', $relative);
        $slug = str_replace(['/', '\\'], '-', $slug);
        $slug = Str::slug($slug);

        return $slug ?: 'index';
    }

    protected static function titleFromContent(string $content, string $slug): string
    {
        if (preg_match('/^#\s+(.+)$/m', $content, $matches)) {
            return trim($matches[1]);
        }

        if ($slug === 'index') {
            return 'Help';
        }

        return Str::title(str_replace('-', ' ', $slug));
    }

    /**
     * Rewrite markdown links that point at our docs to Azuriom page paths.
     *
     * Handles relative links (player/help.md) and absolute GitHub links
     * (https://github.com/Hierosoft/nomcproxy/blob/main/player-commands.md).
     */
    protected static function rewriteLinks(string $content, string $currentRelative, array $slugMap): string
    {
        $currentDir = dirname($currentRelative);
        if ($currentDir === '.') {
            $currentDir = '';
        }

        return preg_replace_callback(
            '/\[([^\]]+)\]\(([^)\s]+)\)/',
            function ($matches) use ($currentDir, $slugMap) {
                $text = $matches[1];
                $rawUrl = $matches[2];

                [$path, $anchor] = self::splitAnchor($rawUrl);
                $resolved = self::resolveDocPath($path, $currentDir, $slugMap);
                if ($resolved === null) {
                    return $matches[0];
                }

                $slug = $slugMap[$resolved];
                $url = $slug === 'index' ? '/' : '/'.$slug;

                return '['.$text.']('.$url.$anchor.')';
            },
            $content
        );
    }

    /**
     * Resolve a link target to a key in the slug map, or null if not ours.
     */
    protected static function resolveDocPath(string $path, string $currentDir, array $slugMap): ?string
    {
        // Absolute GitHub links to this repo
        if (preg_match(
            '#^https?://github\.com/Hierosoft/nomcproxy/blob/[^/]+/(.+)$#',
            $path,
            $m
        )) {
            $path = preg_replace('#^public/#', '', $m[1]);
            // Old root links (player-commands.md) now live under public/player/
            if (! isset($slugMap[$path]) && ! str_contains($path, '/')) {
                $player = 'player/'.$path;
                if (isset($slugMap[$player])) {
                    return $player;
                }
            }
        }

        // Skip other absolute URLs
        if (preg_match('#^https?://#', $path)) {
            return null;
        }

        $resolved = self::resolveRelative($currentDir, $path);
        if (isset($slugMap[$resolved])) {
            return $resolved;
        }

        // Bare filename: search the slug map for a matching basename
        $base = basename($path);
        foreach (array_keys($slugMap) as $key) {
            if (basename($key) === $base) {
                return $key;
            }
        }

        return null;
    }

    protected static function splitAnchor(string $url): array
    {
        $pos = strpos($url, '#');
        if ($pos === false) {
            return [$url, ''];
        }

        return [substr($url, 0, $pos), substr($url, $pos)];
    }

    protected static function resolveRelative(string $baseDir, string $relative): string
    {
        $parts = $baseDir === '' ? [] : explode('/', $baseDir);
        foreach (explode('/', $relative) as $segment) {
            if ($segment === '' || $segment === '.') {
                continue;
            }
            if ($segment === '..') {
                array_pop($parts);
            } else {
                $parts[] = $segment;
            }
        }

        return implode('/', $parts);
    }
}
