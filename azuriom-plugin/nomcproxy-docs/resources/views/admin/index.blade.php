@extends('admin.layouts.admin')

@section('title', 'Nomcproxy Docs')

@section('content')
<div class="container content">
    <h1>Nomcproxy Docs</h1>

    <p>
        Local checkout:
        <code>{{ $repoPath }}</code>
        @if($exists)
            <span class="badge bg-success">present</span>
        @else
            <span class="badge bg-warning">will be cloned on first sync</span>
        @endif
    </p>

    <form method="POST" action="{{ route('nomcproxy-docs.admin.sync') }}" class="mb-3">
        @csrf
        <button type="submit" class="btn btn-primary">
            Update documentation from GitHub
        </button>
    </form>

    @if($indexExists)
        <div class="card mt-4">
            <div class="card-body">
                <h5 class="card-title">Make index.md the home page</h5>
                <p class="text-muted">
                    Relative links in the Markdown are rewritten to Azuriom page URLs during sync.
                </p>
                <form method="POST" action="{{ route('nomcproxy-docs.admin.replace-home') }}" class="d-inline">
                    @csrf
                    <button type="submit" class="btn btn-warning me-2">
                        Replace home page
                    </button>
                </form>
                <form method="POST" action="{{ route('nomcproxy-docs.admin.add-to-home') }}" class="d-inline">
                    @csrf
                    <button type="submit" class="btn btn-outline-primary">
                        Add to home page
                    </button>
                </form>
                <p class="mt-2 small text-muted">
                    "Replace" sets the home message to the index content.
                    "Add" appends a marked block only if it is not already present.
                </p>
            </div>
        </div>
    @else
        <p class="mt-3 text-muted">Sync first to create the index page before setting it as home.</p>
    @endif

    <p class="mt-3 text-muted">
        Clones (if needed) <code>https://github.com/Hierosoft/nomcproxy.git</code>,
        pulls the latest, then upserts every Markdown file under <code>public/</code>
        into Azuriom pages.
    </p>
</div>
@endsection
