using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IAddressService
{
    Task<AddressDto> GetByIdAsync(Guid id);
    Task<List<AddressDto>> GetByUserIdAsync(Guid userId);
    Task<AddressDto> CreateAsync(Guid userId, CreateAddressDto createAddressDto);
    Task<AddressDto> UpdateAsync(Guid id, CreateAddressDto updateAddressDto);
    Task<bool> DeleteAsync(Guid id);
    Task<bool> SetDefaultAddressAsync(Guid userId, Guid addressId);
}