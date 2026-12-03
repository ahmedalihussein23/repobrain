# Security

RepoBrain reads Python source files from a path explicitly supplied by the user. It parses files with Python's standard-library AST module; it does not import or execute indexed modules, make network requests, or collect telemetry. Generated index files include relative source paths and should still be reviewed before sharing because symbol names and import references can reveal project structure. Do not index repositories you are not authorized to inspect. Report security issues privately to the repository owner.
