**BookstoreAPI.Application/BookstoreAPI.Application.csproj**
```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="AutoMapper" Version="12.0.1" />
    <PackageReference Include="AutoMapper.Extensions.Microsoft.DependencyInjection" Version="12.0.1" />
    <PackageReference Include="FluentValidation" Version="11.8.0" />
    <PackageReference Include="FluentValidation.DependencyInjectionExtensions" Version="11.8.0" />
    <PackageReference Include="Microsoft.Extensions.DependencyInjection.Abstractions" Version="8.0.0" />
    <PackageReference Include="Microsoft.Extensions.Logging.Abstractions" Version="8.0.0" />
    <PackageReference Include="System.ComponentModel.Annotations" Version="5.0.0" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\BookstoreAPI.Domain\BookstoreAPI.Domain.csproj" />
  </ItemGroup>

</Project>
```

**BookstoreAPI.Application/DTOs/Auth/RegisterDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Auth;

public class RegisterDto
{
    [Required]
    [EmailAddress]
    public string Email { get; set; } = string.Empty;

    [Required]
    [MinLength(6)]
    public string Password { get; set; } = string.Empty;

    [Required]
    [Compare("Password")]
    public string ConfirmPassword { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string FirstName { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string LastName { get; set; } = string.Empty;

    [Phone]
    public string? PhoneNumber { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Auth/LoginDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Auth;

public class LoginDto
{
    [Required]
    [EmailAddress]
    public string Email { get; set; } = string.Empty;

    [Required]
    public string Password { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Auth/AuthResponseDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Auth;

public class AuthResponseDto
{
    public string Token { get; set; } = string.Empty;
    public DateTime ExpiresAt { get; set; }
    public UserDto User { get; set; } = null!;
}
```

**BookstoreAPI.Application/DTOs/Auth/UserDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Auth;

public class UserDto
{
    public Guid Id { get; set; }
    public string Email { get; set; } = string.Empty;
    public string FirstName { get; set; } = string.Empty;
    public string LastName { get; set; } = string.Empty;
    public string? PhoneNumber { get; set; }
    public string Role { get; set; } = string.Empty;
    public DateTime CreatedAt { get; set; }
    public bool IsActive { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Books/BookDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Books;

public class BookDto
{
    public Guid Id { get; set; }
    public string Title { get; set; } = string.Empty;
    public string Author { get; set; } = string.Empty;
    public string ISBN { get; set; } = string.Empty;
    public string Publisher { get; set; } = string.Empty;
    public DateTime PublicationDate { get; set; }
    public string Description { get; set; } = string.Empty;
    public decimal Price { get; set; }
    public string Category { get; set; } = string.Empty;
    public string? ImageUrl { get; set; }
    public int StockQuantity { get; set; }
    public bool IsActive { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime UpdatedAt { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Books/CreateBookDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Books;

public class CreateBookDto
{
    [Required]
    [MaxLength(200)]
    public string Title { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string Author { get; set; } = string.Empty;

    [Required]
    [MaxLength(20)]
    public string ISBN { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string Publisher { get; set; } = string.Empty;

    [Required]
    public DateTime PublicationDate { get; set; }

    [MaxLength(1000)]
    public string Description { get; set; } = string.Empty;

    [Required]
    [Range(0.01, double.MaxValue)]
    public decimal Price { get; set; }

    [Required]
    [MaxLength(50)]
    public string Category { get; set; } = string.Empty;

    public string? ImageUrl { get; set; }

    [Required]
    [Range(0, int.MaxValue)]
    public int StockQuantity { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Books/UpdateBookDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Books;

public class UpdateBookDto
{
    [MaxLength(200)]
    public string? Title { get; set; }

    [MaxLength(100)]
    public string? Author { get; set; }

    [MaxLength(20)]
    public string? ISBN { get; set; }

    [MaxLength(100)]
    public string? Publisher { get; set; }

    public DateTime? PublicationDate { get; set; }

    [MaxLength(1000)]
    public string? Description { get; set; }

    [Range(0.01, double.MaxValue)]
    public decimal? Price { get; set; }

    [MaxLength(50)]
    public string? Category { get; set; }

    public string? ImageUrl { get; set; }

    [Range(0, int.MaxValue)]
    public int? StockQuantity { get; set; }

    public bool? IsActive { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Books/BookSearchDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Books;

public class BookSearchDto
{
    public string? Title { get; set; }
    public string? Author { get; set; }
    public string? ISBN { get; set; }
    public string? Publisher { get; set; }
    public string? Category { get; set; }
    public decimal? MinPrice { get; set; }
    public decimal? MaxPrice { get; set; }
    public bool? InStock { get; set; }
    public int Page { get; set; } = 1;
    public int PageSize { get; set; } = 10;
    public string SortBy { get; set; } = "Title";
    public string SortOrder { get; set; } = "asc";
}
```

**BookstoreAPI.Application/DTOs/Cart/CartDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Cart;

public class CartDto
{
    public Guid Id { get; set; }
    public Guid UserId { get; set; }
    public List<CartItemDto> Items { get; set; } = new();
    public decimal TotalAmount { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime UpdatedAt { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Cart/CartItemDto.cs**
```csharp
using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Cart;

public class CartItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal TotalPrice { get; set; }
    public DateTime AddedAt { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Cart/AddToCartDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Cart;

public class AddToCartDto
{
    [Required]
    public Guid BookId { get; set; }

    [Required]
    [Range(1, int.MaxValue)]
    public int Quantity { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Cart/UpdateCartItemDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Cart;

public class UpdateCartItemDto
{
    [Required]
    [Range(1, int.MaxValue)]
    public int Quantity { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/OrderDto.cs**
```csharp
using BookstoreAPI.Application.DTOs.Auth;

namespace BookstoreAPI.Application.DTOs.Orders;

public class OrderDto
{
    public Guid Id { get; set; }
    public string OrderNumber { get; set; } = string.Empty;
    public Guid UserId { get; set; }
    public UserDto User { get; set; } = null!;
    public List<OrderItemDto> Items { get; set; } = new();
    public decimal SubTotal { get; set; }
    public decimal Tax { get; set; }
    public decimal ShippingCost { get; set; }
    public decimal TotalAmount { get; set; }
    public string Status { get; set; } = string.Empty;
    public string PaymentStatus { get; set; } = string.Empty;
    public string PaymentMethod { get; set; } = string.Empty;
    public AddressDto ShippingAddress { get; set; } = null!;
    public AddressDto BillingAddress { get; set; } = null!;
    public DateTime OrderDate { get; set; }
    public DateTime? ShippedDate { get; set; }
    public DateTime? DeliveredDate { get; set; }
    public string? TrackingNumber { get; set; }
    public string? Notes { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/OrderItemDto.cs**
```csharp
using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Orders;

public class OrderItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal TotalPrice { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/CreateOrderDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class CreateOrderDto
{
    [Required]
    public Guid ShippingAddressId { get; set; }

    [Required]
    public Guid BillingAddressId { get; set; }

    [Required]
    public string PaymentMethod { get; set; } = string.Empty;

    [Required]
    public PaymentDetailsDto PaymentDetails { get; set; } = null!;

    public string? Notes { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/PaymentDetailsDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class PaymentDetailsDto
{
    [Required]
    [CreditCard]
    public string CardNumber { get; set; } = string.Empty;

    [Required]
    public string CardHolderName { get; set; } = string.Empty;

    [Required]
    [RegularExpression(@"^(0[1-9]|1[0-2])\/\d{2}$")]
    public string ExpiryDate { get; set; } = string.Empty;

    [Required]
    [RegularExpression(@"^\d{3,4}$")]
    public string CVV { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Orders/UpdateOrderStatusDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class UpdateOrderStatusDto
{
    [Required]
    public string Status { get; set; } = string.Empty;

    public string? TrackingNumber { get; set; }
    public string? Notes { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/AddressDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Orders;

public class AddressDto
{
    public Guid Id { get; set; }
    public string Street { get; set; } = string.Empty;
    public string City { get; set; } = string.Empty;
    public string State { get; set; } = string.Empty;
    public string PostalCode { get; set; } = string.Empty;
    public string Country { get; set; } = string.Empty;
    public bool IsDefault { get; set; }
    public string AddressType { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Orders/CreateAddressDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class CreateAddressDto
{
    [Required]
    [MaxLength(200)]
    public string Street { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string City { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string State { get; set; } = string.Empty;

    [Required]
    [MaxLength(20)]
    public string PostalCode { get; set; } = string.Empty;

    [Required]
    [MaxLength(100)]
    public string Country { get; set; } = string.Empty;

    public bool IsDefault { get; set; }

    [Required]
    public string AddressType { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Returns/ReturnRequestDto.cs**
```csharp
using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.DTOs.Returns;

public class ReturnRequestDto
{
    public Guid Id { get; set; }
    public string RequestNumber { get; set; } = string.Empty;
    public Guid OrderId { get; set; }
    public OrderDto Order { get; set; } = null!;
    public List<ReturnItemDto> Items { get; set; } = new();
    public string Reason { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public string Status { get; set; } = string.Empty;
    public decimal RefundAmount { get; set; }
    public DateTime RequestDate { get; set; }
    public DateTime? ProcessedDate { get; set; }
    public string? AdminNotes { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Returns/ReturnItemDto.cs**
```csharp
using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Returns;

public class ReturnItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal RefundAmount { get; set; }
    public string Condition { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Returns/CreateReturnRequestDto.cs**
```csharp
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
```

**BookstoreAPI.Application/DTOs/Returns/CreateReturnItemDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Returns;

public class CreateReturnItemDto
{
    [Required]
    public Guid BookId { get; set; }

    [Required]
    [Range(1, int.MaxValue)]
    public int Quantity { get; set; }

    [Required]
    [MaxLength(50)]
    public string Condition { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/DTOs/Returns/ProcessReturnRequestDto.cs**
```csharp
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
```

**BookstoreAPI.Application/DTOs/Common/PagedResultDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Common;

public class PagedResultDto<T>
{
    public List<T> Items { get; set; } = new();
    public int TotalCount { get; set; }
    public int Page { get; set; }
    public int PageSize { get; set; }
    public int TotalPages { get; set; }
    public bool HasNextPage { get; set; }
    public bool HasPreviousPage { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Common/ApiResponseDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Common;

public class ApiResponseDto<T>
{
    public bool Success { get; set; }
    public string Message { get; set; } = string.Empty;
    public T? Data { get; set; }
    public List<string> Errors { get; set; } = new();
}
```

**BookstoreAPI.Application/Interfaces/Repositories/IUserRepository.cs**
```csharp
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IUserRepository
{
    Task<User?> GetByIdAsync(Guid id);
    Task<User?> GetByEmailAsync(string email);
    Task<List<User>> GetAllAsync();
    Task<User> CreateAsync(User user);
    Task<User> UpdateAsync(User user);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task<bool> EmailExistsAsync(string email);
}
```

**BookstoreAPI.Application/Interfaces/Repositories/IBookRepository.cs**
```csharp
using BookstoreAPI.Application.DTOs.Books;
using BookstoreAPI.Application.DTOs.Common;
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IBookRepository
{
    Task<Book?> GetByIdAsync(Guid id);
    Task<Book?> GetByISBNAsync(string isbn);
    Task<List<Book>> GetAllAsync();
    Task<PagedResultDto<Book>> SearchAsync(BookSearchDto searchDto);
    Task<Book> CreateAsync(Book book);
    Task<Book> UpdateAsync(Book book);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task<bool> ISBNExistsAsync(string isbn);
    Task UpdateStockAsync(Guid bookId, int quantity);
    Task<List<Book>> GetByIdsAsync(List<Guid> ids);
}
```

**BookstoreAPI.Application/Interfaces/Repositories/ICartRepository.cs**
```csharp
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface ICartRepository
{
    Task<Cart?> GetByUserIdAsync(Guid userId);
    Task<Cart?> GetByIdAsync(Guid id);
    Task<Cart> CreateAsync(Cart cart);
    Task<Cart> UpdateAsync(Cart cart);
    Task DeleteAsync(Guid id);
    Task<CartItem?> GetCartItemAsync(Guid cartId, Guid bookId);
    Task<CartItem> AddItemAsync(CartItem cartItem);
    Task<CartItem> UpdateItemAsync(CartItem cartItem);
    Task DeleteItemAsync(Guid cartItemId);
    Task ClearCartAsync(Guid cartId);
}
```

**BookstoreAPI.Application/Interfaces/Repositories/IOrderRepository.cs**
```csharp
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IOrderRepository
{
    Task<Order?> GetByIdAsync(Guid id);
    Task<Order?> GetByOrderNumberAsync(string orderNumber);
    Task<List<Order>> GetByUserIdAsync(Guid userId);
    Task<List<Order>> GetAllAsync();
    Task<Order> CreateAsync(Order order);
    Task<Order> UpdateAsync(Order order);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task<string> GenerateOrderNumberAsync();
}
```

**BookstoreAPI.Application/Interfaces/Repositories/IAddressRepository.cs**
```csharp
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
```

**BookstoreAPI.Application/Interfaces/Repositories/IReturnRequestRepository.cs**
```csharp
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
```

**BookstoreAPI.Application/Interfaces/Services/IAuthService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Auth;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IAuthService
{
    Task<AuthResponseDto> RegisterAsync(RegisterDto registerDto);
    Task<AuthResponseDto> LoginAsync(LoginDto loginDto);
    Task<UserDto> GetUserByIdAsync(Guid userId);
    Task<UserDto> UpdateUserAsync(Guid userId, UpdateUserDto updateUserDto);
    Task<bool> ChangePasswordAsync(Guid userId, ChangePasswordDto changePasswordDto);
    Task<bool> DeactivateUserAsync(Guid userId);
    Task<List<UserDto>> GetAllUsersAsync();
}
```

**BookstoreAPI.Application/DTOs/Auth/UpdateUserDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Auth;

public class UpdateUserDto
{
    [MaxLength(100)]
    public string? FirstName { get; set; }

    [MaxLength(100)]
    public string? LastName { get; set; }

    [Phone]
    public string? PhoneNumber { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Auth/ChangePasswordDto.cs**
```csharp
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Auth;

public class ChangePasswordDto
{
    [Required]
    public string CurrentPassword { get; set; } = string.Empty;

    [Required]
    [MinLength(6)]
    public string NewPassword { get; set; } = string.Empty;

    [Required]
    [Compare("NewPassword")]
    public string ConfirmNewPassword { get; set; } = string.Empty;
}
```

**BookstoreAPI.Application/Interfaces/Services/IBookService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Books;
using BookstoreAPI.Application.DTOs.Common;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IBookService
{
    Task<BookDto> GetByIdAsync(Guid id);
    Task<BookDto?> GetByISBNAsync(string isbn);
    Task<List<BookDto>> GetAllAsync();
    Task<PagedResultDto<BookDto>> SearchAsync(BookSearchDto searchDto);
    Task<BookDto> CreateAsync(CreateBookDto createBookDto);
    Task<BookDto> UpdateAsync(Guid id, UpdateBookDto updateBookDto);
    Task<bool> DeleteAsync(Guid id);
    Task<bool> UpdateStockAsync(Guid bookId, int quantity);
    Task<List<BookDto>> GetByIdsAsync(List<Guid> ids);
}
```

**BookstoreAPI.Application/Interfaces/Services/ICartService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Cart;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface ICartService
{
    Task<CartDto> GetCartByUserIdAsync(Guid userId);
    Task<CartDto> AddToCartAsync(Guid userId, AddToCartDto addToCartDto);
    Task<CartDto> UpdateCartItemAsync(Guid userId, Guid cartItemId, UpdateCartItemDto updateCartItemDto);
    Task<bool> RemoveFromCartAsync(Guid userId, Guid cartItemId);
    Task<bool> ClearCartAsync(Guid userId);
    Task<int> GetCartItemCountAsync(Guid userId);
}
```

**BookstoreAPI.Application/Interfaces/Services/IOrderService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IOrderService
{
    Task<OrderDto> GetByIdAsync(Guid id);
    Task<OrderDto?> GetByOrderNumberAsync(string orderNumber);
    Task<List<OrderDto>> GetOrdersByUserIdAsync(Guid userId);
    Task<List<OrderDto>> GetAllOrdersAsync();
    Task<OrderDto> CreateOrderAsync(Guid userId, CreateOrderDto createOrderDto);
    Task<OrderDto> UpdateOrderStatusAsync(Guid id, UpdateOrderStatusDto updateOrderStatusDto);
    Task<bool> CancelOrderAsync(Guid id);
}
```

**BookstoreAPI.Application/Interfaces/Services/IAddressService.cs**
```csharp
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
```

**BookstoreAPI.Application/Interfaces/Services/IReturnService.cs**
```csharp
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
```

**BookstoreAPI.Application/Interfaces/Services/IPaymentService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IPaymentService
{
    Task<PaymentResultDto> ProcessPaymentAsync(decimal amount, PaymentDetailsDto paymentDetails);
    Task<PaymentResultDto> RefundPaymentAsync(string transactionId, decimal amount);
    Task<PaymentStatusDto> GetPaymentStatusAsync(string transactionId);
}
```

**BookstoreAPI.Application/DTOs/Orders/PaymentResultDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Orders;

public class PaymentResultDto
{
    public bool Success { get; set; }
    public string TransactionId { get; set; } = string.Empty;
    public string Status { get; set; } = string.Empty;
    public string Message { get; set; } = string.Empty;
    public decimal Amount { get; set; }
    public DateTime ProcessedAt { get; set; }
}
```

**BookstoreAPI.Application/DTOs/Orders/PaymentStatusDto.cs**
```csharp
namespace BookstoreAPI.Application.DTOs.Orders;

public class PaymentStatusDto
{
    public string TransactionId { get; set; } = string.Empty;
    public string Status { get; set; } = string.Empty;
    public decimal Amount { get; set; }
    public DateTime ProcessedAt { get; set; }
}
```

**BookstoreAPI.Application/Interfaces/Services/IEmailService.cs**
```csharp
using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IEmailService
{
    Task SendOrderConfirmationAsync(string email, OrderDto order);