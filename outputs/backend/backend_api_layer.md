**BookstoreAPI.API/BookstoreAPI.API.csproj**
```xml
<Project Sdk="Microsoft.NET.Sdk.Web">

  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="8.0.0" />
    <PackageReference Include="Microsoft.AspNetCore.OpenApi" Version="8.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Design" Version="8.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.SqlServer" Version="8.0.0" />
    <PackageReference Include="Swashbuckle.AspNetCore" Version="6.5.0" />
    <PackageReference Include="System.IdentityModel.Tokens.Jwt" Version="7.0.3" />
    <PackageReference Include="FluentValidation.AspNetCore" Version="11.3.0" />
    <PackageReference Include="Serilog.AspNetCore" Version="8.0.0" />
    <PackageReference Include="Serilog.Sinks.Console" Version="5.0.0" />
    <PackageReference Include="Serilog.Sinks.File" Version="5.0.0" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\BookstoreAPI.Application\BookstoreAPI.Application.csproj" />
    <ProjectReference Include="..\BookstoreAPI.Infrastructure\BookstoreAPI.Infrastructure.csproj" />
  </ItemGroup>

</Project>
```

**BookstoreAPI.API/appsettings.json**
```json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=BookstoreDB;Trusted_Connection=true;MultipleActiveResultSets=true"
  },
  "JwtSettings": {
    "SecretKey": "your-super-secret-key-that-is-at-least-32-characters-long",
    "Issuer": "BookstoreAPI",
    "Audience": "BookstoreAPI",
    "ExpirationInMinutes": 60,
    "RefreshTokenExpirationInDays": 7
  },
  "EmailSettings": {
    "SmtpServer": "smtp.gmail.com",
    "SmtpPort": 587,
    "SenderEmail": "noreply@bookstore.com",
    "SenderName": "Bookstore",
    "Username": "",
    "Password": ""
  },
  "PaymentSettings": {
    "MockPaymentEnabled": true,
    "PaymentGatewayUrl": "https://api.mockpayment.com",
    "ApiKey": "mock-api-key"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*"
}
```

**BookstoreAPI.API/appsettings.Development.json**
```json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=BookstoreDB_Dev;Trusted_Connection=true;MultipleActiveResultSets=true"
  },
  "JwtSettings": {
    "SecretKey": "development-super-secret-key-that-is-at-least-32-characters-long"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning",
      "BookstoreAPI": "Debug"
    }
  }
}
```

**BookstoreAPI.API/Program.cs**
```csharp
using BookstoreAPI.API.Extensions;
using BookstoreAPI.API.Middleware;
using BookstoreAPI.Application;
using BookstoreAPI.Infrastructure;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;
using Microsoft.OpenApi.Models;
using Serilog;
using System.Text;

var builder = WebApplication.CreateBuilder(args);

// Configure Serilog
Log.Logger = new LoggerConfiguration()
    .ReadFrom.Configuration(builder.Configuration)
    .Enrich.FromLogContext()
    .WriteTo.Console()
    .WriteTo.File("logs/bookstore-.txt", rollingInterval: RollingInterval.Day)
    .CreateLogger();

builder.Host.UseSerilog();

// Add services to the container
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();

// Configure Swagger with JWT
builder.Services.AddSwaggerGen(c =>
{
    c.SwaggerDoc("v1", new OpenApiInfo 
    { 
        Title = "Bookstore API", 
        Version = "v1",
        Description = "Online Bookstore API with JWT Authentication"
    });
    
    c.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme
    {
        Description = "JWT Authorization header using the Bearer scheme. Enter 'Bearer' [space] and then your token in the text input below.",
        Name = "Authorization",
        In = ParameterLocation.Header,
        Type = SecuritySchemeType.ApiKey,
        Scheme = "Bearer"
    });
    
    c.AddSecurityRequirement(new OpenApiSecurityRequirement
    {
        {
            new OpenApiSecurityScheme
            {
                Reference = new OpenApiReference
                {
                    Type = ReferenceType.SecurityScheme,
                    Id = "Bearer"
                }
            },
            Array.Empty<string>()
        }
    });
});

// Configure JWT Authentication
var jwtSettings = builder.Configuration.GetSection("JwtSettings");
var secretKey = jwtSettings["SecretKey"];

builder.Services.AddAuthentication(options =>
{
    options.DefaultAuthenticateScheme = JwtBearerDefaults.AuthenticationScheme;
    options.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
})
.AddJwtBearer(options =>
{
    options.TokenValidationParameters = new TokenValidationParameters
    {
        ValidateIssuer = true,
        ValidateAudience = true,
        ValidateLifetime = true,
        ValidateIssuerSigningKey = true,
        ValidIssuer = jwtSettings["Issuer"],
        ValidAudience = jwtSettings["Audience"],
        IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secretKey!)),
        ClockSkew = TimeSpan.Zero
    };
});

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminOnly", policy => policy.RequireRole("Admin"));
    options.AddPolicy("UserOnly", policy => policy.RequireRole("User"));
});

// Add CORS
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", policy =>
    {
        policy.AllowAnyOrigin()
              .AllowAnyMethod()
              .AllowAnyHeader();
    });
});

// Register Application and Infrastructure services
builder.Services.AddApplicationServices();
builder.Services.AddInfrastructureServices(builder.Configuration);

// Register API services
builder.Services.AddApiServices();

var app = builder.Build();

// Configure the HTTP request pipeline
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI(c =>
    {
        c.SwaggerEndpoint("/swagger/v1/swagger.json", "Bookstore API V1");
        c.RoutePrefix = string.Empty;
    });
}

app.UseHttpsRedirection();

app.UseCors("AllowAll");

app.UseMiddleware<ExceptionHandlingMiddleware>();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();

try
{
    Log.Information("Starting Bookstore API");
    app.Run();
}
catch (Exception ex)
{
    Log.Fatal(ex, "Application terminated unexpectedly");
}
finally
{
    Log.CloseAndFlush();
}
```

**BookstoreAPI.API/Extensions/ServiceCollectionExtensions.cs**
```csharp
using FluentValidation;
using FluentValidation.AspNetCore;

namespace BookstoreAPI.API.Extensions;

public static class ServiceCollectionExtensions
{
    public static IServiceCollection AddApiServices(this IServiceCollection services)
    {
        // Add FluentValidation
        services.AddFluentValidationAutoValidation();
        services.AddFluentValidationClientsideAdapters();
        services.AddValidatorsFromAssemblyContaining<Program>();

        // Add HTTP Context Accessor
        services.AddHttpContextAccessor();

        return services;
    }
}
```

**BookstoreAPI.API/Middleware/ExceptionHandlingMiddleware.cs**
```csharp
using BookstoreAPI.Application.Common.Exceptions;
using System.Net;
using System.Text.Json;

namespace BookstoreAPI.API.Middleware;

public class ExceptionHandlingMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<ExceptionHandlingMiddleware> _logger;

    public ExceptionHandlingMiddleware(RequestDelegate next, ILogger<ExceptionHandlingMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "An unhandled exception occurred");
            await HandleExceptionAsync(context, ex);
        }
    }

    private static async Task HandleExceptionAsync(HttpContext context, Exception exception)
    {
        context.Response.ContentType = "application/json";

        var response = new ErrorResponse();

        switch (exception)
        {
            case ValidationException validationEx:
                response.Message = "Validation failed";
                response.Details = validationEx.Errors.Select(e => e.ErrorMessage).ToList();
                context.Response.StatusCode = (int)HttpStatusCode.BadRequest;
                break;

            case NotFoundException notFoundEx:
                response.Message = notFoundEx.Message;
                context.Response.StatusCode = (int)HttpStatusCode.NotFound;
                break;

            case UnauthorizedException unauthorizedEx:
                response.Message = unauthorizedEx.Message;
                context.Response.StatusCode = (int)HttpStatusCode.Unauthorized;
                break;

            case ForbiddenException forbiddenEx:
                response.Message = forbiddenEx.Message;
                context.Response.StatusCode = (int)HttpStatusCode.Forbidden;
                break;

            case BadRequestException badRequestEx:
                response.Message = badRequestEx.Message;
                context.Response.StatusCode = (int)HttpStatusCode.BadRequest;
                break;

            default:
                response.Message = "An error occurred while processing your request";
                context.Response.StatusCode = (int)HttpStatusCode.InternalServerError;
                break;
        }

        var jsonResponse = JsonSerializer.Serialize(response, new JsonSerializerOptions
        {
            PropertyNamingPolicy = JsonNamingPolicy.CamelCase
        });

        await context.Response.WriteAsync(jsonResponse);
    }
}

public class ErrorResponse
{
    public string Message { get; set; } = string.Empty;
    public List<string>? Details { get; set; }
}
```

**BookstoreAPI.API/Controllers/AuthController.cs**
```csharp
using BookstoreAPI.Application.Features.Auth.Commands.Login;
using BookstoreAPI.Application.Features.Auth.Commands.RefreshToken;
using BookstoreAPI.Application.Features.Auth.Commands.Register;
using BookstoreAPI.Application.Features.Auth.Commands.Logout;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class AuthController : ControllerBase
{
    private readonly IMediator _mediator;

    public AuthController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpPost("register")]
    public async Task<IActionResult> Register([FromBody] RegisterCommand command)
    {
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPost("login")]
    public async Task<IActionResult> Login([FromBody] LoginCommand command)
    {
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPost("refresh-token")]
    public async Task<IActionResult> RefreshToken([FromBody] RefreshTokenCommand command)
    {
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPost("logout")]
    [Authorize]
    public async Task<IActionResult> Logout()
    {
        var userId = User.FindFirst("userId")?.Value;
        if (string.IsNullOrEmpty(userId))
        {
            return Unauthorized();
        }

        var command = new LogoutCommand { UserId = Guid.Parse(userId) };
        await _mediator.Send(command);
        return Ok(new { message = "Logged out successfully" });
    }

    [HttpGet("me")]
    [Authorize]
    public async Task<IActionResult> GetCurrentUser()
    {
        var userId = User.FindFirst("userId")?.Value;
        var email = User.FindFirst("email")?.Value;
        var role = User.FindFirst("role")?.Value;

        return Ok(new
        {
            userId,
            email,
            role
        });
    }
}
```

**BookstoreAPI.API/Controllers/BooksController.cs**
```csharp
using BookstoreAPI.Application.Features.Books.Commands.CreateBook;
using BookstoreAPI.Application.Features.Books.Commands.DeleteBook;
using BookstoreAPI.Application.Features.Books.Commands.UpdateBook;
using BookstoreAPI.Application.Features.Books.Queries.GetBookById;
using BookstoreAPI.Application.Features.Books.Queries.GetBooks;
using BookstoreAPI.Application.Features.Books.Queries.SearchBooks;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class BooksController : ControllerBase
{
    private readonly IMediator _mediator;

    public BooksController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    public async Task<IActionResult> GetBooks([FromQuery] GetBooksQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("{id}")]
    public async Task<IActionResult> GetBook(Guid id)
    {
        var query = new GetBookByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("search")]
    public async Task<IActionResult> SearchBooks([FromQuery] SearchBooksQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPost]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> CreateBook([FromBody] CreateBookCommand command)
    {
        var result = await _mediator.Send(command);
        return CreatedAtAction(nameof(GetBook), new { id = result.Id }, result);
    }

    [HttpPut("{id}")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateBook(Guid id, [FromBody] UpdateBookCommand command)
    {
        if (id != command.Id)
        {
            return BadRequest("ID mismatch");
        }

        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpDelete("{id}")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> DeleteBook(Guid id)
    {
        var command = new DeleteBookCommand { Id = id };
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpPost("{id}/stock")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateStock(Guid id, [FromBody] UpdateStockRequest request)
    {
        var command = new UpdateBookCommand 
        { 
            Id = id, 
            StockQuantity = request.Quantity 
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpGet("categories")]
    public async Task<IActionResult> GetCategories()
    {
        // This would typically come from a separate query
        var categories = new[]
        {
            "Fiction", "Non-Fiction", "Science Fiction", "Fantasy", "Mystery",
            "Romance", "Thriller", "Biography", "History", "Science", "Technology",
            "Business", "Self-Help", "Health", "Travel", "Cooking", "Art", "Religion"
        };
        
        return Ok(categories);
    }

    [HttpGet("authors")]
    public async Task<IActionResult> GetAuthors([FromQuery] string? search = null)
    {
        // This would typically come from a separate query to get distinct authors
        var query = new SearchBooksQuery 
        { 
            Author = search,
            PageSize = 100 
        };
        
        var result = await _mediator.Send(query);
        var authors = result.Items
            .Select(b => b.Author)
            .Distinct()
            .OrderBy(a => a)
            .ToList();
            
        return Ok(authors);
    }

    [HttpGet("publishers")]
    public async Task<IActionResult> GetPublishers([FromQuery] string? search = null)
    {
        // This would typically come from a separate query to get distinct publishers
        var query = new SearchBooksQuery 
        { 
            Publisher = search,
            PageSize = 100 
        };
        
        var result = await _mediator.Send(query);
        var publishers = result.Items
            .Select(b => b.Publisher)
            .Distinct()
            .OrderBy(p => p)
            .ToList();
            
        return Ok(publishers);
    }
}

public class UpdateStockRequest
{
    public int Quantity { get; set; }
}
```

**BookstoreAPI.API/Controllers/CartController.cs**
```csharp
using BookstoreAPI.Application.Features.Cart.Commands.AddToCart;
using BookstoreAPI.Application.Features.Cart.Commands.ClearCart;
using BookstoreAPI.Application.Features.Cart.Commands.RemoveFromCart;
using BookstoreAPI.Application.Features.Cart.Commands.UpdateCartItem;
using BookstoreAPI.Application.Features.Cart.Queries.GetCart;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class CartController : ControllerBase
{
    private readonly IMediator _mediator;

    public CartController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    public async Task<IActionResult> GetCart()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPost("items")]
    public async Task<IActionResult> AddToCart([FromBody] AddToCartCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPut("items/{bookId}")]
    public async Task<IActionResult> UpdateCartItem(Guid bookId, [FromBody] UpdateCartItemRequest request)
    {
        var command = new UpdateCartItemCommand
        {
            UserId = GetCurrentUserId(),
            BookId = bookId,
            Quantity = request.Quantity
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpDelete("items/{bookId}")]
    public async Task<IActionResult> RemoveFromCart(Guid bookId)
    {
        var command = new RemoveFromCartCommand
        {
            UserId = GetCurrentUserId(),
            BookId = bookId
        };
        
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpDelete]
    public async Task<IActionResult> ClearCart()
    {
        var command = new ClearCartCommand { UserId = GetCurrentUserId() };
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpGet("count")]
    public async Task<IActionResult> GetCartItemCount()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        
        var totalItems = result.Items.Sum(i => i.Quantity);
        return Ok(new { count = totalItems });
    }

    [HttpGet("total")]
    public async Task<IActionResult> GetCartTotal()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        
        return Ok(new 
        { 
            subtotal = result.Subtotal,
            tax = result.Tax,
            total = result.Total
        });
    }

    private Guid GetCurrentUserId()
    {
        var userId = User.FindFirst("userId")?.Value;
        if (string.IsNullOrEmpty(userId))
        {
            throw new UnauthorizedAccessException("User ID not found in token");
        }
        return Guid.Parse(userId);
    }
}

public class UpdateCartItemRequest
{
    public int Quantity { get; set; }
}
```

**BookstoreAPI.API/Controllers/OrdersController.cs**
```csharp
using BookstoreAPI.Application.Features.Orders.Commands.CancelOrder;
using BookstoreAPI.Application.Features.Orders.Commands.CreateOrder;
using BookstoreAPI.Application.Features.Orders.Commands.ProcessRefund;
using BookstoreAPI.Application.Features.Orders.Commands.UpdateOrderStatus;
using BookstoreAPI.Application.Features.Orders.Queries.GetOrderById;
using BookstoreAPI.Application.Features.Orders.Queries.GetOrders;
using BookstoreAPI.Application.Features.Orders.Queries.GetUserOrders;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class OrdersController : ControllerBase
{
    private readonly IMediator _mediator;

    public OrdersController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> GetOrders([FromQuery] GetOrdersQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("my-orders")]
    public async Task<IActionResult> GetMyOrders([FromQuery] GetUserOrdersQuery query)
    {
        query.UserId = GetCurrentUserId();
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("{id}")]
    public async Task<IActionResult> GetOrder(Guid id)
    {
        var query = new GetOrderByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        
        // Check if user owns this order or is admin
        var currentUserId = GetCurrentUserId();
        var isAdmin = User.IsInRole("Admin");
        
        if (result.UserId != currentUserId && !isAdmin)
        {
            return Forbid();
        }
        
        return Ok(result);
    }

    [HttpPost]
    public async Task<IActionResult> CreateOrder([FromBody] CreateOrderCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return CreatedAtAction(nameof(GetOrder), new { id = result.Id }, result);
    }

    [HttpPost("{id}/cancel")]
    public async Task<IActionResult> CancelOrder(Guid id)
    {
        var command = new CancelOrderCommand 
        { 
            Id = id, 
            UserId = GetCurrentUserId() 
        };
        
        await _mediator.Send(command);
        return Ok(new { message = "Order cancelled successfully" });
    }

    [HttpPost("{id}/refund")]
    public async Task<IActionResult> ProcessRefund(Guid id, [FromBody] ProcessRefundRequest request)
    {
        var command = new ProcessRefundCommand
        {
            OrderId = id,
            UserId = GetCurrentUserId(),
            Reason = request.Reason,
            RefundAmount = request.RefundAmount
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPut("{id}/status")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateOrderStatus(Guid id, [FromBody] UpdateOrderStatusRequest request)
    {
        var command = new UpdateOrderStatusCommand
        {
            OrderId = id,
            Status = request.Status,
            TrackingNumber = request.TrackingNumber,
            Notes = request.Notes
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpGet("{id}/tracking")]
    public async Task<IActionResult> GetOrderTracking(Guid id)
    {
        var query = new GetOrderByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        
        // Check if user owns this order or is admin
        var currentUserId = GetCurrentUserId();
        var isAdmin = User.IsInRole("Admin");
        
        if (result.UserId != currentUserId && !isAdmin)
        {
            return Forbid();
        }
        
        return Ok(new
        {
            orderId = result.Id,
            status = result.Status,
            trackingNumber = result.TrackingNumber,
            estimatedDelivery = result.EstimatedDeliveryDate,
            shippingAddress = result.ShippingAddress
        });
    }

    [HttpPost("{id}/return")]
    public async Task<IActionResult> RequestReturn(Guid id, [FromBody] ReturnRequestRequest request)
    {
        // This would typically be a separate command
        var command = new ProcessRefundCommand
        {
            OrderId = id,
            UserId = GetCurrentUserId(),
            Reason = request.Reason,
            RefundAmount = null // Will be calculated
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    private Guid GetCurrentUserId()
    {
        var userId = User.FindFirst("userId")?.Value;
        if (string.IsNullOrEmpty(userId))
        {
            throw new UnauthorizedAccessException("User ID not found in token");
        }
        return Guid.Parse(userId);
    }
}

public class ProcessRefundRequest
{
    public string Reason { get; set; } = string.Empty;
    public decimal? RefundAmount { get; set; }
}

public class UpdateOrderStatusRequest
{
    public string Status { get; set; } = string.Empty;
    public string? TrackingNumber { get; set; }
    public string? Notes { get; set; }
}

public class ReturnRequestRequest
{
    public string Reason { get; set; } = string.Empty;
    public List<Guid>? ItemIds { get; set; }
}
```

**BookstoreAPI.API/Controllers/UsersController.cs**
```csharp
using BookstoreAPI.Application.Features.Users.Commands.UpdateUserProfile;
using BookstoreAPI.Application.Features.Users.Commands.AddUserAddress;
using BookstoreAPI.Application.Features.Users.Commands.UpdateUserAddress;
using BookstoreAPI.Application.Features.Users.Commands.DeleteUserAddress;
using BookstoreAPI.Application.Features.Users.Queries.GetUserProfile;
using BookstoreAPI.Application.Features.Users.Queries.GetUserAddresses;
using BookstoreAPI.Application.Features.Orders.Queries.GetUserOrders;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class UsersController : ControllerBase
{
    private readonly IMediator _mediator;

    public UsersController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet("profile")]
    public async Task<IActionResult> GetProfile()
    {
        var userId = GetCurrentUserId();
        var query = new GetUserProfileQuery { UserId = userId };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPut("profile")]
    public async Task<IActionResult> UpdateProfile([FromBody] UpdateUserProfileCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpGet("addresses")]
    public async Task<IActionResult> GetAddresses()
    {
        var userId = GetCurrentUserId();
        var query = new GetUserAddressesQuery { UserId = userId };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPost("addresses")]
    public async Task<IActionResult> AddAddress([FromBody] AddUserAddressCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return CreatedAtAction(nameof(GetAddresses), result);
    }

    [HttpPut("addresses/{addressId}")]
    public async Task<IActionResult> UpdateAddress(Guid addressId, [FromBody] UpdateUserAddressCommand command)
    {
        command.UserId = GetCurrentUserId();
        command.AddressId = addressId;
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpDelete("addresses/{addressId}")]
    public async Task<IActionResult> DeleteAddress(Guid addressId)
    {
        var command = new DeleteUserAddressCommand
        {
            UserId = GetCurrentUserId(),
            AddressId = addressId
        };
        
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpGet("orders")]
    public async Task<IActionResult> GetOrderHistory([FromQuery] GetUserOrdersQuery query)
    {
        query.UserId = GetCurrentUserId();
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("orders/summary")]
    public async Task<IActionResult> GetOrderSummary()
    {
        var userId = GetCurrentUserId();