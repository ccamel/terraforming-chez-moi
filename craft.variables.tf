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

variable "vectorcraft_version" {
  description = "VectorCraft WebAssembly release to install"
  type        = string
  default     = "0.25.2"
}

variable "vectorcraft_sha256" {
  description = "SHA-256 of the VectorCraft web release archive"
  type        = string
  default     = "34c2d50ea1a6638191a45b8805610a26dd0a29327f1e8f8d42e190f752f900ec"
}

variable "pdfcraft_version" {
  description = "PdfCraft WebAssembly release to install"
  type        = string
  default     = "0.23.2"
}

variable "pdfcraft_sha256" {
  description = "SHA-256 of the PdfCraft web release archive"
  type        = string
  default     = "b5e754838b000e4ad1633cfe9f73b268a3a1dc905ffcfbfdbadd530c9358dedb"
}
