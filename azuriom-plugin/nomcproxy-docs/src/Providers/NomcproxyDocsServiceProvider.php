<?php

namespace Azuriom\Plugin\NomcproxyDocs\Providers;

use Azuriom\Extensions\Plugin\BasePluginServiceProvider;
use Azuriom\Plugin\NomcproxyDocs\Commands\SyncCommand;

class NomcproxyDocsServiceProvider extends BasePluginServiceProvider
{
    public function register(): void
    {
        $this->commands([
            SyncCommand::class,
        ]);
    }

    public function boot(): void
    {
        $this->loadViews();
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
