using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Returns;

public class ProcessReturnRequestDto
{
    [Required]
    public string Status { get; set; } = string.Empty;

    [Range(0, double.MaxValue)]
    public decimal? RefundAmount { get; set; }

    [MaxLength(500)]
    public string? AdminNotes { get; set; }
}