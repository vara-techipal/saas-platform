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

variable "subscription_id" {
  type        = string
  description = "Azure Subscription ID"
}

variable "tenant_id" {
  type        = string
  description = "Azure Tenant ID"
}

variable "client_id" {
  type        = string
  description = "Service Principal Client ID"
}

variable "client_secret" {
  type        = string
  description = "Service Principal Client Secret"
  sensitive   = true
}

