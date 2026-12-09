<?php

namespace Azuriom\Plugin\NomcproxyDocs\Providers;

use Azuriom\Extensions\Plugin\BasePluginServiceProvider;
use Azuriom\Plugin\NomcproxyDocs\Commands\SyncCommand;
use Illuminate\Support\Facades\Log;

class NomcproxyDocsServiceProvider extends BasePluginServiceProvider
{
    public function register(): void
    {
        try {
            $this->commands([
                SyncCommand::class,
            ]);
        } catch (\Throwable $e) {
            Log::error('nomcproxy-docs: failed to register commands', [
                'error' => $e->getMessage(),
            ]);
        }
    }

    public function boot(): void
    {
        try {
            $this->loadViews();
        } catch (\Throwable $e) {
            Log::warning('nomcproxy-docs: loadViews failed', [
                'error' => $e->getMessage(),
            ]);
        }

        $this->registerAdminNavigation();
    }

    /**
     * Admin sidebar entry.
     *
     * @return array<string, array<string, string>>
     */
    protected function adminNavigation(): array
    {
        return [
            'nomcproxy-docs' => [
                'name' => 'Nomcproxy Docs',
                'icon' => 'bi bi-book',
                'route' => 'nomcproxy-docs.admin.index',
            ],
        ];
    }
}
