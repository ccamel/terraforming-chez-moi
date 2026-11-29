variable "craft_port" {
  description = "LAN port on the Synology host for the Craft web applications"
  type        = number
  default     = 8767
}

variable "designcraft_version" {
  description = "DesignCraft WebAssembly release to install"
  type        = string
  default     = "0.22.0"
}

variable "designcraft_sha256" {
  description = "SHA-256 of the DesignCraft web release archive"
  type        = string
  default     = "8c7359147ee37299e06c3b3a1bac14bdae28abe1f69f6c0a05522358959ddaa9"
}
