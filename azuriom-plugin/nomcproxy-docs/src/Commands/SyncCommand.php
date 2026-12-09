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
            $content = self::rewriteLinks($raw, $relative, $slugMap);
            $title = self::titleFromContent($content, $slug);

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

        return Str::title(str_replace('-', ' ', $slug));
    }

    /**
     * Rewrite relative markdown links to Azuriom page paths.
     */
    protected static function rewriteLinks(string $content, string $currentRelative, array $slugMap): string
    {
        $currentDir = dirname($currentRelative);
        if ($currentDir === '.') {
            $currentDir = '';
        }

        return preg_replace_callback(
            '/\[([^\]]+)\]\(([^)]+\.md)(#[^)]*)?\)/',
            function ($matches) use ($currentDir, $slugMap) {
                $text = $matches[1];
                $target = $matches[2];
                $anchor = $matches[3] ?? '';

                // Resolve relative path
                $resolved = self::resolveRelative($currentDir, $target);
                if (! isset($slugMap[$resolved])) {
                    return $matches[0]; // leave unchanged
                }

                $slug = $slugMap[$resolved];
                $url = $slug === 'index' ? '/' : '/'.$slug;

                return '['.$text.']('.$url.$anchor.')';
            },
            $content
        );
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
