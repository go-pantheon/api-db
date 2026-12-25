# go-pantheon

**go-pantheon** is a production-ready game server framework designed for building high-performance, highly available game server clusters using microservices architecture.

# api-db

**api-db** defines the API protocol for server clusters using Protocol Buffer IDL.

## Features

- Protocol-first design using Protobuf
- MongoDB database integration
- Version control for database schema

## Code Generation

api-db will be introduced as a submodule in projects like roma(game server) and caesar(administrating system), and the projects will provide tools to generate the corresponding code.

## Contributing

If you have any suggestions or feedback, please feel free to open an issue or submit a `pull request`.

## License

Distributed under the MIT License. See `LICENSE` for more information.

## Development checks

Run `python3 -B tools/check.py quick` from the repository root. See [check prerequisites and commands](docs/conventions.md) and [repository layout](docs/architecture.md).

After preparing the tools, run `python3 -B tools/quality.py install` once per checkout to install the hooks.
