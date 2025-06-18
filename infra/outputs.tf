output "resource_group_name" {
  description = "The RG we created"
  value       = azurerm_resource_group.rg.name
}

output "resource_group_location" {
  description = "The location of the RG"
  value       = azurerm_resource_group.rg.location
}
