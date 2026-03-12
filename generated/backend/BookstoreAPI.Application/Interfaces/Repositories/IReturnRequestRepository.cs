using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IReturnRequestRepository
{
    Task<ReturnRequest?> GetByIdAsync(Guid id);
    Task<ReturnRequest?> GetByRequestNumberAsync(string requestNumber);
    Task<List<ReturnRequest>> GetByUserIdAsync(Guid userId);
    Task<List<ReturnRequest>> GetAllAsync();
    Task<ReturnRequest> CreateAsync(ReturnRequest returnRequest);
    Task<ReturnRequest> UpdateAsync(ReturnRequest returnRequest);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task<string> GenerateRequestNumberAsync();
}