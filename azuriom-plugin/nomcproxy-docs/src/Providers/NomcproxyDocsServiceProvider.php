<?php

namespace Azuriom\Plugin\NomcproxyDocs\Providers;

use Azuriom\Plugin\NomcproxyDocs\Commands\SyncCommand;
use Illuminate\Support\ServiceProvider;

class NomcproxyDocsServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        $this->commands([
            SyncCommand::class,
        ]);
    }

    public function boot(): void
    {
        $this->registerAdminNavigation();
    }

    /**
     * Admin sidebar entry.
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
