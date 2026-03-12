using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IAddressRepository
{
    Task<Address?> GetByIdAsync(Guid id);
    Task<List<Address>> GetByUserIdAsync(Guid userId);
    Task<Address> CreateAsync(Address address);
    Task<Address> UpdateAsync(Address address);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task SetDefaultAddressAsync(Guid userId, Guid addressId, string addressType);
}