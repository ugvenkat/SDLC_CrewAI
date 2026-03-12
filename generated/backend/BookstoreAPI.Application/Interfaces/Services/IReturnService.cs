using BookstoreAPI.Application.DTOs.Returns;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IReturnService
{
    Task<ReturnRequestDto> GetByIdAsync(Guid id);
    Task<ReturnRequestDto?> GetByRequestNumberAsync(string requestNumber);
    Task<List<ReturnRequestDto>> GetByUserIdAsync(Guid userId);
    Task<List<ReturnRequestDto>> GetAllAsync();
    Task<ReturnRequestDto> CreateReturnRequestAsync(Guid userId, CreateReturnRequestDto createReturnRequestDto);
    Task<ReturnRequestDto> ProcessReturnRequestAsync(Guid id, ProcessReturnRequestDto processReturnRequestDto);
    Task<bool> CancelReturnRequestAsync(Guid id);
}