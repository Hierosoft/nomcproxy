<?php

namespace Azuriom\Plugin\NomcproxyDocs\Providers;

use Illuminate\Foundation\Support\Providers\RouteServiceProvider as ServiceProvider;
use Illuminate\Support\Facades\Route;

class RouteServiceProvider extends ServiceProvider
{
    public function boot(): void
    {
        $this->routes(function () {
            Route::prefix('admin/nomcproxy-docs')
                ->middleware(['web', 'auth', 'can:admin.access'])
                ->name('nomcproxy-docs.admin.')
                ->group(base_path('plugins/nomcproxy-docs/routes/admin.php'));
        });
    }
}
