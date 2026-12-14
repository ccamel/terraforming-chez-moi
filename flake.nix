{
  description = "Terraforming Chez Moi development environment";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
  };

  outputs =
    { nixpkgs, ... }:
    let
      supportedSystems = [
        "aarch64-darwin"
        "x86_64-linux"
        "aarch64-linux"
      ];

      forAllSystems = nixpkgs.lib.genAttrs supportedSystems;
    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = import nixpkgs {
            inherit system;
            config.allowUnfree = true;
          };
        in
        {
          default = pkgs.mkShell {
            packages = [
              pkgs.actionlint
              pkgs.age
              pkgs.ansible
              pkgs.ansible-lint
              pkgs.ansible-language-server
              pkgs.bash-language-server
              pkgs.docker
              pkgs.docker-compose
              pkgs.dockerfile-language-server
              pkgs.git
              pkgs.go
              pkgs.just
              pkgs.marksman
              pkgs.nil
              pkgs.nodejs
              (pkgs.python3.withPackages (ps: [
                ps.python-hcl2
                ps.pyyaml
                ps.tabulate
              ]))
              pkgs.python3Packages.pip
              pkgs.python3Packages.virtualenv
              pkgs.pyright
              pkgs.ruff
              pkgs.shellcheck
              pkgs.deadnix
              pkgs.nixfmt
              pkgs.sops
              pkgs.statix
              pkgs.terraform
              pkgs.terraform-docs
              pkgs.tflint
              pkgs.terraform-ls
              pkgs.yamllint
              pkgs.yaml-language-server
            ];

            shellHook = ''
              echo "terraforming-chez-moi development environment loaded"
              echo "Run 'just' to see available recipes"
            '';
          };
        }
      );
    };
}
