using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Returns;

public class CreateReturnRequestDto
{
    [Required]
    public Guid OrderId { get; set; }

    [Required]
    public List<CreateReturnItemDto> Items { get; set; } = new();

    [Required]
    [MaxLength(100)]
    public string Reason { get; set; } = string.Empty;

    [MaxLength(500)]
    public string Description { get; set; } = string.Empty;
}