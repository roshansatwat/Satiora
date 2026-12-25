"""Self-contained feature packages. Each one exposes a Flask blueprint `bp`.

Not registered in app.py yet. Register a feature only when it is ready:

    from features.fridge_scanner import bp as fridge_scanner
    app.register_blueprint(fridge_scanner)
"""
