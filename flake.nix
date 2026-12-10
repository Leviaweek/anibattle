{
  description = "AniBattle dev shell (Python/uv Backend + Vue/TypeScript/Vite/Yarn Frontend)";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (
        pkgs:
        let
          python = pkgs.python314;
          runtimeLibs = with pkgs; [
            stdenv.cc.cc.lib
            zlib
          ];
        in
        {
          default = pkgs.mkShell {
            packages = with pkgs; [
              # Frontend
              nodejs_24
              yarn

              # Backend (Python)
              python
              uv
              ruff
              basedpyright
            ];

            env = {
              UV_PYTHON = "${python}/bin/python";
              UV_PYTHON_DOWNLOADS = "never";
            }
            // pkgs.lib.optionalAttrs pkgs.stdenv.hostPlatform.isLinux {
              LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath runtimeLibs;
            };

            shellHook = ''
              export PATH="$PWD/Frontend/node_modules/.bin:$PATH"
            '';
          };
        }
      );
    };
}
