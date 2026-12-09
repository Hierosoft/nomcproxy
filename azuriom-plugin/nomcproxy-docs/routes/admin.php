<?php

use Azuriom\Plugin\NomcproxyDocs\Controllers\Admin\DocsController;
use Illuminate\Support\Facades\Route;

Route::get('/', [DocsController::class, 'index'])->name('index');
Route::post('/sync', [DocsController::class, 'sync'])->name('sync');
Route::post('/replace-home', [DocsController::class, 'replaceHome'])->name('replace-home');
Route::post('/add-to-home', [DocsController::class, 'addToHome'])->name('add-to-home');
