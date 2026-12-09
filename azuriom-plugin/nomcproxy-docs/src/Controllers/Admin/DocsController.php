<?php

namespace Azuriom\Plugin\NomcproxyDocs\Controllers\Admin;

use Azuriom\Http\Controllers\Controller;
use Azuriom\Plugin\NomcproxyDocs\Commands\SyncCommand;
use Illuminate\Http\RedirectResponse;
use Illuminate\View\View;

class DocsController extends Controller
{
    /**
     * Show the admin page with the update button.
     */
    public function index(): View
    {
        $repoPath = SyncCommand::repoPath();
        $indexExists = \Azuriom\Models\Page::where('slug', 'index')->exists();

        return view('nomcproxy-docs::admin.index', [
            'repoPath' => $repoPath,
            'exists' => is_dir($repoPath.'/.git'),
            'indexExists' => $indexExists,
        ]);
    }

    /**
     * Clone (if needed), pull, and sync pages.
     */
    public function sync(): RedirectResponse
    {
        try {
            $result = SyncCommand::runSync();
            $message = "Synced {$result['synced']} page(s), skipped {$result['skipped']} unchanged.";

            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('success', $message);
        } catch (\Throwable $e) {
            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('error', 'Sync failed: '.$e->getMessage());
        }
    }

    /**
     * Replace the home page message with the index content.
     */
    public function replaceHome(): RedirectResponse
    {
        try {
            SyncCommand::replaceHome();

            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('success', 'Home page message replaced with index.md content.');
        } catch (\Throwable $e) {
            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('error', 'Failed: '.$e->getMessage());
        }
    }

    /**
     * Add the index content as a non-redundant block to the home page.
     */
    public function addToHome(): RedirectResponse
    {
        try {
            SyncCommand::addToHome();

            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('success', 'Index block added to home page (or already present).');
        } catch (\Throwable $e) {
            return redirect()
                ->route('nomcproxy-docs.admin.index')
                ->with('error', 'Failed: '.$e->getMessage());
        }
    }
}
