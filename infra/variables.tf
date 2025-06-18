variable "location" {
  type        = string
  description = "Azure region for all resources"
  default     = "Australia East"
}

variable "rg_name" {
  type        = string
  description = "Name of the resource group"
  default     = "rg-servecv-mvp"
}
