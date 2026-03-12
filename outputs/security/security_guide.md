# Comprehensive Security Implementation Guide for Online Bookstore Application

## 1. Security Architecture Overview

### 1.1 Security Architecture Diagram

```
┌─────────────────┐    HTTPS/TLS 1.3    ┌─────────────────┐
│   React Client  │◄──────────────────►│  Load Balancer  │
│   (Frontend)    │                     │   + WAF         │
└─────────────────┘                     └─────────────────┘
                                                │
                                        ┌─────────────────┐
                                        │  API Gateway    │
                                        │  (Rate Limiting)│
                                        └─────────────────┘
                                                │
                                        ┌─────────────────┐
                                        │  .NET Core API  │
                                        │  (Backend)      │
                                        └─────────────────┘
                                                │
                                        ┌─────────────────┐
                                        │  SQL Server     │
                                        │  (TDE Enabled)  │
                                        └─────────────────┘
```

### 1.2 Security Layers

1. **Perimeter Security**: WAF, DDoS protection, IP filtering
2. **Application Security**: Input validation, authentication, authorization
3. **Data Security**: Encryption at rest and in transit, data masking
4. **Infrastructure Security**: Network segmentation, monitoring, logging
5. **Operational Security**: Security monitoring, incident response

### 1.3 Security Principles

- **Zero Trust Architecture**: Never trust, always verify
- **Defense in Depth**: Multiple security layers
- **Principle of Least Privilege**: Minimal access rights
- **Secure by Design**: Security built into development lifecycle

## 2. OWASP Top 10 Threat Analysis and Mitigations

### 2.1 A01:2021 – Broken Access Control

**Threats:**
- Unauthorized access to admin panel
- Users accessing other users' order history
- Privilege escalation attacks

**Mitigations:**

```csharp
// .NET Core Authorization Policy
public void ConfigureServices(IServiceCollection services)
{
    services.AddAuthorization(options =>
    {
        options.AddPolicy("AdminOnly", policy => 
            policy.RequireRole("Admin"));
        options.AddPolicy("UserOrAdmin", policy => 
            policy.RequireRole("User", "Admin"));
        options.AddPolicy("ResourceOwner", policy =>
            policy.Requirements.Add(new ResourceOwnerRequirement()));
    });
}

// Resource-based authorization
[Authorize(Policy = "ResourceOwner")]
[HttpGet("orders/{orderId}")]
public async Task<IActionResult> GetOrder(int orderId)
{
    var order = await _orderService.GetOrderAsync(orderId);
    var authResult = await _authorizationService
        .AuthorizeAsync(User, order, "ResourceOwner");
    
    if (!authResult.Succeeded)
        return Forbid();
    
    return Ok(order);
}
```

### 2.2 A02:2021 – Cryptographic Failures

**Threats:**
- Weak password hashing
- Unencrypted sensitive data
- Weak encryption algorithms

**Mitigations:**

```csharp
// Password hashing with BCrypt
public class PasswordService
{
    public string HashPassword(string password)
    {
        return BCrypt.Net.BCrypt.HashPassword(password, 12);
    }
    
    public bool VerifyPassword(string password, string hash)
    {
        return BCrypt.Net.BCrypt.Verify(password, hash);
    }
}

// Data encryption service
public class EncryptionService
{
    private readonly byte[] _key;
    
    public string EncryptSensitiveData(string plainText)
    {
        using var aes = Aes.Create();
        aes.Key = _key;
        aes.GenerateIV();
        
        using var encryptor = aes.CreateEncryptor();
        using var msEncrypt = new MemoryStream();
        using var csEncrypt = new CryptoStream(msEncrypt, encryptor, CryptoStreamMode.Write);
        using var swEncrypt = new StreamWriter(csEncrypt);
        
        swEncrypt.Write(plainText);
        
        return Convert.ToBase64String(aes.IV.Concat(msEncrypt.ToArray()).ToArray());
    }
}
```

### 2.3 A03:2021 – Injection

**Threats:**
- SQL injection in search functionality
- NoSQL injection
- Command injection

**Mitigations:**

```csharp
// Parameterized queries with Entity Framework
public async Task<List<Book>> SearchBooksAsync(string title, string author, string isbn)
{
    return await _context.Books
        .Where(b => 
            (string.IsNullOrEmpty(title) || b.Title.Contains(title)) &&
            (string.IsNullOrEmpty(author) || b.Author.Contains(author)) &&
            (string.IsNullOrEmpty(isbn) || b.ISBN == isbn))
        .ToListAsync();
}

// Input validation
public class BookSearchRequest
{
    [StringLength(100, ErrorMessage = "Title must be less than 100 characters")]
    [RegularExpression(@"^[a-zA-Z0-9\s\-\.]+$", ErrorMessage = "Invalid characters in title")]
    public string Title { get; set; }
    
    [StringLength(100, ErrorMessage = "Author must be less than 100 characters")]
    [RegularExpression(@"^[a-zA-Z\s\-\.]+$", ErrorMessage = "Invalid characters in author")]
    public string Author { get; set; }
    
    [RegularExpression(@"^[0-9\-X]+$", ErrorMessage = "Invalid ISBN format")]
    public string ISBN { get; set; }
}
```

### 2.4 A04:2021 – Insecure Design

**Threats:**
- Insufficient business logic validation
- Missing security controls in design
- Inadequate threat modeling

**Mitigations:**

```csharp
// Business logic validation
public class OrderService
{
    public async Task<Result<Order>> CreateOrderAsync(CreateOrderRequest request)
    {
        // Validate inventory
        foreach (var item in request.Items)
        {
            var book = await _bookRepository.GetByIdAsync(item.BookId);
            if (book.StockQuantity < item.Quantity)
            {
                return Result<Order>.Failure($"Insufficient stock for {book.Title}");
            }
        }
        
        // Validate user limits
        var userOrders = await _orderRepository.GetUserOrdersInLastHourAsync(request.UserId);
        if (userOrders.Count >= 5)
        {
            return Result<Order>.Failure("Order limit exceeded");
        }
        
        // Create order with atomic transaction
        using var transaction = await _context.Database.BeginTransactionAsync();
        try
        {
            var order = new Order(request.UserId, request.Items);
            await _orderRepository.AddAsync(order);
            
            // Update inventory
            foreach (var item in request.Items)
            {
                await _inventoryService.ReserveStockAsync(item.BookId, item.Quantity);
            }
            
            await transaction.CommitAsync();
            return Result<Order>.Success(order);
        }
        catch
        {
            await transaction.RollbackAsync();
            throw;
        }
    }
}
```

### 2.5 A05:2021 – Security Misconfiguration

**Threats:**
- Default credentials
- Unnecessary features enabled
- Missing security headers

**Mitigations:**

```csharp
// Security headers middleware
public class SecurityHeadersMiddleware
{
    public async Task InvokeAsync(HttpContext context, RequestDelegate next)
    {
        context.Response.Headers.Add("X-Content-Type-Options", "nosniff");
        context.Response.Headers.Add("X-Frame-Options", "DENY");
        context.Response.Headers.Add("X-XSS-Protection", "1; mode=block");
        context.Response.Headers.Add("Referrer-Policy", "strict-origin-when-cross-origin");
        context.Response.Headers.Add("Content-Security-Policy", 
            "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'");
        context.Response.Headers.Add("Strict-Transport-Security", 
            "max-age=31536000; includeSubDomains");
        
        await next(context);
    }
}

// Startup configuration
public void Configure(IApplicationBuilder app, IWebHostEnvironment env)
{
    if (!env.IsDevelopment())
    {
        app.UseHsts();
        app.UseHttpsRedirection();
    }
    
    app.UseMiddleware<SecurityHeadersMiddleware>();
    app.UseAuthentication();
    app.UseAuthorization();
}
```

### 2.6 A06:2021 – Vulnerable and Outdated Components

**Threats:**
- Known vulnerabilities in dependencies
- Outdated libraries
- Unpatched components

**Mitigations:**

```xml
<!-- Directory.Build.props for centralized package management -->
<Project>
  <PropertyGroup>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <WarningsAsErrors />
    <WarningsNotAsErrors>NU1701</WarningsNotAsErrors>
  </PropertyGroup>
  
  <ItemGroup>
    <PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="6.0.10" />
    <PackageReference Include="BCrypt.Net-Next" Version="4.0.3" />
    <PackageReference Include="Serilog.AspNetCore" Version="6.0.1" />
  </ItemGroup>
</Project>
```

```bash
# Automated vulnerability scanning
dotnet list package --vulnerable --include-transitive
npm audit
```

### 2.7 A07:2021 – Identification and Authentication Failures

**Threats:**
- Weak password policies
- Session fixation
- Brute force attacks

**Mitigations:**

```csharp
// Account lockout policy
public class AccountLockoutService
{
    private readonly IMemoryCache _cache;
    private const int MaxAttempts = 5;
    private const int LockoutMinutes = 15;
    
    public async Task<bool> IsAccountLockedAsync(string email)
    {
        var key = $"lockout_{email}";
        return _cache.TryGetValue(key, out _);
    }
    
    public async Task RecordFailedAttemptAsync(string email)
    {
        var key = $"attempts_{email}";
        var attempts = _cache.Get<int>(key);
        attempts++;
        
        if (attempts >= MaxAttempts)
        {
            _cache.Set($"lockout_{email}", true, TimeSpan.FromMinutes(LockoutMinutes));
            _cache.Remove(key);
        }
        else
        {
            _cache.Set(key, attempts, TimeSpan.FromMinutes(LockoutMinutes));
        }
    }
}

// Password policy validation
public class PasswordPolicy
{
    public static bool IsValid(string password)
    {
        if (string.IsNullOrEmpty(password) || password.Length < 12)
            return false;
            
        var hasUpper = password.Any(char.IsUpper);
        var hasLower = password.Any(char.IsLower);
        var hasDigit = password.Any(char.IsDigit);
        var hasSpecial = password.Any(c => "!@#$%^&*()_+-=[]{}|;:,.<>?".Contains(c));
        
        return hasUpper && hasLower && hasDigit && hasSpecial;
    }
}
```

### 2.8 A08:2021 – Software and Data Integrity Failures

**Threats:**
- Unsigned packages
- Insecure CI/CD pipelines
- Code tampering

**Mitigations:**

```yaml
# GitHub Actions security
name: Security Scan
on: [push, pull_request]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Run CodeQL Analysis
      uses: github/codeql-action/init@v2
      with:
        languages: csharp, javascript
    - name: Run Dependency Check
      run: |
        dotnet list package --vulnerable --include-transitive
        npm audit --audit-level high
    - name: Run SAST Scan
      uses: securecodewarrior/github-action-add-sarif@v1
```

### 2.9 A09:2021 – Security Logging and Monitoring Failures

**Threats:**
- Insufficient logging
- Missing security monitoring
- Log tampering

**Mitigations:**

```csharp
// Security event logging
public class SecurityEventLogger
{
    private readonly ILogger<SecurityEventLogger> _logger;
    
    public void LogLoginAttempt(string email, string ipAddress, bool success)
    {
        _logger.LogInformation("Login attempt: {Email} from {IP} - {Result}",
            email, ipAddress, success ? "Success" : "Failed");
    }
    
    public void LogSuspiciousActivity(string userId, string activity, string details)
    {
        _logger.LogWarning("Suspicious activity: User {UserId} - {Activity} - {Details}",
            userId, activity, details);
    }
    
    public void LogDataAccess(string userId, string resource, string action)
    {
        _logger.LogInformation("Data access: User {UserId} {Action} {Resource}",
            userId, action, resource);
    }
}

// Serilog configuration
public static void Main(string[] args)
{
    Log.Logger = new LoggerConfiguration()
        .MinimumLevel.Information()
        .MinimumLevel.Override("Microsoft", LogEventLevel.Warning)
        .Enrich.FromLogContext()
        .Enrich.WithProperty("Application", "BookstoreAPI")
        .WriteTo.Console()
        .WriteTo.File("logs/bookstore-.txt", rollingInterval: RollingInterval.Day)
        .WriteTo.Seq("http://localhost:5341")
        .CreateLogger();
}
```

### 2.10 A10:2021 – Server-Side Request Forgery (SSRF)

**Threats:**
- Internal network scanning
- Cloud metadata access
- Port scanning

**Mitigations:**

```csharp
// HTTP client with SSRF protection
public class SecureHttpClient
{
    private readonly HttpClient _httpClient;
    private readonly List<string> _blockedHosts = new()
    {
        "localhost", "127.0.0.1", "0.0.0.0", "::1",
        "169.254.169.254", // AWS metadata
        "metadata.google.internal" // GCP metadata
    };
    
    public async Task<string> GetAsync(string url)
    {
        if (!Uri.TryCreate(url, UriKind.Absolute, out var uri))
            throw new ArgumentException("Invalid URL");
            
        if (_blockedHosts.Contains(uri.Host.ToLower()))
            throw new SecurityException("Blocked host");
            
        if (uri.Scheme != "https")
            throw new SecurityException("Only HTTPS allowed");
            
        return await _httpClient.GetStringAsync(uri);
    }
}
```

## 3. Authentication Implementation (JWT, MFA)

### 3.1 JWT Authentication Service

```csharp
public class JwtAuthenticationService
{
    private readonly IConfiguration _configuration;
    private readonly UserManager<ApplicationUser> _userManager;
    
    public async Task<AuthenticationResult> AuthenticateAsync(LoginRequest request)
    {
        var user = await _userManager.FindByEmailAsync(request.Email);
        if (user == null || !await _userManager.CheckPasswordAsync(user, request.Password))
        {
            return AuthenticationResult.Failed("Invalid credentials");
        }
        
        if (user.TwoFactorEnabled)
        {
            // Generate and send 2FA code
            var token = await _userManager.GenerateTwoFactorTokenAsync(user, "Email");
            await _emailService.SendTwoFactorCodeAsync(user.Email, token);
            
            return AuthenticationResult.RequiresTwoFactor(user.Id);
        }
        
        var jwtToken = await GenerateJwtTokenAsync(user);
        var refreshToken = GenerateRefreshToken();
        
        user.RefreshToken = refreshToken;
        user.RefreshTokenExpiryTime = DateTime.UtcNow.AddDays(7);
        await _userManager.UpdateAsync(user);
        
        return AuthenticationResult.Success(jwtToken, refreshToken);
    }
    
    private async Task<string> GenerateJwtTokenAsync(ApplicationUser user)
    {
        var tokenHandler = new JwtSecurityTokenHandler();
        var key = Encoding.ASCII.GetBytes(_configuration["Jwt:Secret"]);
        var roles = await _userManager.GetRolesAsync(user);
        
        var claims = new List<Claim>
        {
            new(ClaimTypes.NameIdentifier, user.Id),
            new(ClaimTypes.Email, user.Email),
            new("jti", Guid.NewGuid().ToString())
        };
        
        claims.AddRange(roles.Select(role => new Claim(ClaimTypes.Role, role)));
        
        var tokenDescriptor = new SecurityTokenDescriptor
        {
            Subject = new ClaimsIdentity(claims),
            Expires = DateTime.UtcNow.AddMinutes(15),
            SigningCredentials = new SigningCredentials(
                new SymmetricSecurityKey(key), 
                SecurityAlgorithms.HmacSha256Signature),
            Issuer = _configuration["Jwt:Issuer"],
            Audience = _configuration["Jwt:Audience"]
        };
        
        var token = tokenHandler.CreateToken(tokenDescriptor);
        return tokenHandler.WriteToken(token);
    }
}
```

### 3.2 Multi-Factor Authentication

```csharp
public class TwoFactorAuthenticationService
{
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly IEmailService _emailService;
    
    public async Task<bool> VerifyTwoFactorTokenAsync(string userId, string token)
    {
        var user = await _userManager.FindByIdAsync(userId);
        if (user == null) return false;
        
        var isValid = await _userManager.VerifyTwoFactorTokenAsync(user, "Email", token);
        
        if (isValid)
        {
            // Reset failed attempts
            await _userManager.ResetAccessFailedCountAsync(user);
        }
        else
        {
            // Increment failed attempts
            await _userManager.AccessFailedAsync(user);
        }
        
        return isValid;
    }
    
    public async Task EnableTwoFactorAsync(string userId)
    {
        var user = await _userManager.FindByIdAsync(userId);
        if (user != null)
        {
            await _userManager.SetTwoFactorEnabledAsync(user, true);
        }
    }
}
```

### 3.3 JWT Configuration

```csharp
public void ConfigureServices(IServiceCollection services)
{
    services.AddAuthentication(options =>
    {
        options.DefaultAuthenticateScheme = JwtBearerDefaults.AuthenticationScheme;
        options.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
    })
    .AddJwtBearer(options =>
    {
        options.RequireHttpsMetadata = true;
        options.SaveToken = true;
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = new SymmetricSecurityKey(
                Encoding.ASCII.GetBytes(Configuration["Jwt:Secret"])),
            ValidateIssuer = true,
            ValidIssuer = Configuration["Jwt:Issuer"],
            ValidateAudience = true,
            ValidAudience = Configuration["Jwt:Audience"],
            ValidateLifetime = true,
            ClockSkew = TimeSpan.Zero,
            RequireExpirationTime = true
        };
        
        options.Events = new JwtBearerEvents
        {
            OnAuthenticationFailed = context =>
            {
                if (context.Exception.GetType() == typeof(SecurityTokenExpiredException))
                {
                    context.Response.Headers.Add("Token-Expired", "true");
                }
                return Task.CompletedTask;
            }
        };
    });
}
```

## 4. Authorization and RBAC Design

### 4.1 Role-Based Access Control Model

```csharp
public static class Roles
{
    public const string Admin = "Admin";
    public const string User = "User";
    public const string Manager = "Manager";
}

public static class Permissions
{
    public const string ViewBooks = "books:view";
    public const string CreateBooks = "books:create";
    public const string UpdateBooks = "books:update";
    public const string DeleteBooks = "books:delete";
    public const string ViewOrders = "orders:view";
    public const string CreateOrders = "orders:create";
    public const string UpdateOrders = "orders:update";
    public const string ViewAllOrders = "orders:view:all";
    public const string ManageInventory = "inventory:manage";
    public const string ViewReports = "reports:view";
}

public class RolePermissionSeeder
{
    public static async Task SeedAsync(RoleManager<IdentityRole> roleManager)
    {
        var roles = new Dictionary<string, string[]>
        {
            [Roles.Admin] = new[]
            {
                Permissions.ViewBooks, Permissions.CreateBooks, Permissions.UpdateBooks, Permissions.DeleteBooks,
                Permissions.ViewOrders, Permissions.CreateOrders, Permissions.UpdateOrders, Permissions.ViewAllOrders,
                Permissions.ManageInventory, Permissions.ViewReports
            },
            [Roles.Manager] = new[]
            {
                Permissions.ViewBooks, Permissions.CreateBooks, Permissions.UpdateBooks,
                Permissions.ViewOrders, Permissions.ViewAllOrders, Permissions.ManageInventory, Permissions.ViewReports
            },
            [Roles.User] = new[]
            {
                Permissions.ViewBooks, Permissions.ViewOrders, Permissions.CreateOrders
            }
        };
        
        foreach (var (roleName, permissions) in roles)
        {
            if (!await roleManager.RoleExistsAsync(roleName))
            {
                var role = new IdentityRole(roleName);
                await roleManager.CreateAsync(role);
                
                foreach (var permission in permissions)
                {
                    await roleManager.AddClaimAsync(role, new Claim("permission", permission));
                }
            }
        }
    }
}
```

### 4.2 Permission-Based Authorization

```csharp
public class PermissionRequirement : IAuthorizationRequirement
{
    public string Permission { get; }
    
    public PermissionRequirement(string permission)
    {
        Permission = permission;
    }
}

public class PermissionAuthorizationHandler : AuthorizationHandler<PermissionRequirement>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context,
        PermissionRequirement requirement)
    {
        var permissions = context.User.Claims
            .Where(c => c.Type == "permission")
            .Select(c => c.Value);
            
        if (permissions.Contains(requirement.Permission))
        {
            context.Succeed(requirement);
        }
        
        return Task.CompletedTask;
    }
}

// Usage in controllers
[Authorize(Policy = "RequirePermission:books:create")]
[HttpPost]
public async Task<IActionResult> CreateBook(CreateBookRequest request)
{
    // Implementation
}
```

### 4.3 Resource-Based Authorization

```csharp
public class ResourceOwnerRequirement : IAuthorizationRequirement { }

public class ResourceOwnerAuthorizationHandler : 
    AuthorizationHandler<ResourceOwnerRequirement, Order>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context,
        ResourceOwnerRequirement requirement,
        Order resource)
    {
        var userId = context.User.FindFirst(ClaimTypes.NameIdentifier)?.Value;
        var isAdmin = context.User.IsInRole(Roles.Admin);
        
        if (isAdmin || resource.UserId == userId)
        {
            context.Succeed(requirement);
        }
        
        return Task.CompletedTask;
    }
}
```

## 5. Data Encryption at Rest and in Transit

### 5.1 Encryption at Rest

```sql
-- SQL Server Transparent Data Encryption (TDE)
USE master;
GO

-- Create master key
CREATE MASTER KEY ENCRYPTION BY PASSWORD = 'StrongPassword123!';
GO

-- Create certificate
CREATE CERTIFICATE BookstoreDBCert
WITH SUBJECT = 'Bookstore Database Certificate';
GO

-- Use the certificate to create database encryption key
USE BookstoreDB;
GO

CREATE DATABASE ENCRYPTION KEY
WITH ALGORITHM = AES_256
ENCRYPTION BY SERVER CERTIFICATE BookstoreDBCert;
GO

-- Enable TDE
ALTER DATABASE BookstoreDB
SET ENCRYPTION ON;
GO
```

```csharp
// Application-level encryption for sensitive fields
public class SensitiveDataConverter : ValueConverter<string, string>
{
    public SensitiveDataConverter(IDataProtector protector) : base(
        v => protector.Protect(v),
        v => protector.Unprotect(v))
    {
    }
}

// Entity configuration
public class UserConfiguration : IEntityTypeConfiguration<User>
{
    private readonly IDataProtector _protector;
    
    public UserConfiguration(IDataProtectionProvider provider)
    {
        _protector = provider.CreateProtector("UserData");
    }
    
    public void Configure(EntityTypeBuilder<User> builder)
    {
        builder.Property(e => e.CreditCardNumber)
            .HasConversion(new SensitiveDataConverter(_protector));
            
        builder.Property(e => e.SSN)
            .HasConversion(new SensitiveDataConverter(_protector));
    }
}
```

### 5.2 Encryption in Transit

```csharp
// HTTPS configuration
public void ConfigureServices(IServiceCollection services)
{
    services.AddHsts(options =>
    {
        options.Preload = true;
        options.IncludeSubDomains = true;
        options.MaxAge = TimeSpan.FromDays(365);
    });
    
    services.AddHttpsRedirection(options =>
    {
        options.RedirectStatusCode = StatusCodes.Status308PermanentRedirect;
        options.HttpsPort = 443;
    });
}

public void Configure(IApplicationBuilder app, IWebHostEnvironment env)
{
    if (!env.IsDevelopment())
    {
        app.UseHsts();
    }
    
    app.UseHttpsRedirection();
}
```

```json
// appsettings.json - Connection string with encryption
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=localhost;Database=BookstoreDB;Trusted_Connection=true;Encrypt=true;TrustServerCertificate=false;Connection Timeout=30;"
  }
}
```

## 6. SQL Injection Prevention

### 6.1 Entity Framework Best Practices

```csharp
// Safe parameterized queries
public class BookRepository
{
    private readonly BookstoreContext _context;
    
    public async Task<List<Book>> SearchBooksAsync(BookSearchCriteria criteria)
    {
        var query = _context.Books.AsQueryable();
        
        if (!string.IsNullOrEmpty(criteria.Title))
        {
            query = query.Where(b => EF.Functions.Like(b.Title, $"%{criteria.Title}%"));
        }
        
        if (!string.IsNullOrEmpty(criteria.Author))
        {
            query = query.Where(b => EF.Functions.Like(b.Author, $"%{criteria.Author}%"));
        }
        
        if (!string.IsNullOrEmpty(criteria.ISBN))
        {
            query = query.Where(b => b.ISBN == criteria.ISBN);
        }
        
        return await query.ToListAsync();
    }
    
    // Raw SQL with parameters (when necessary)
    public async Task<List<Book>> GetBooksByComplexCriteriaAsync(string category, decimal minPrice, decimal maxPrice)
    {
        return await _context.Books
            .FromSqlRaw(@"
                SELECT * FROM Books 
                WHERE Category = {0} 
                AND Price BETWEEN {1} AND {2}
                ORDER BY Title", 
                category, minPrice, maxPrice)
            .ToListAsync();
    }
}
```

### 6.2 Input Validation and Sanitization

```csharp
public class BookSearchValidator : AbstractValidator<BookSearchRequest>
{
    public BookSearchValidator()
    {
        RuleFor(x => x.Title)
            .MaximumLength(100)
            .Matches(@"^[a-zA-Z0-9\s\-\.\,\!\?\'\"]*$")
            .When(x => !string.IsNullOrEmpty(x.Title));
            
        RuleFor(x => x.Author)
            .MaximumLength(100)
            .Matches(@"^[a-zA-Z\s\-\.\']*$")
            .When(x => !string.IsNullOrEmpty(x.Author));
            
        RuleFor(x => x.ISBN)
            .Matches(@"^[0-9\-X]*$")
            .Length(10, 17)
            .When(x => !string.IsNullOrEmpty(x.ISBN));
            
        RuleFor(x => x.MinPrice)
            .GreaterThanOrEqualTo(0)
            .LessThanOrEqualTo(x => x.MaxPrice)
            .When(x => x.MinPrice.HasValue);
            
        RuleFor(x => x.MaxPrice)
            .GreaterThanOrEqualTo(0)
            .LessThan(10000)
            .When(x => x.MaxPrice.HasValue);
    }
}

// Input sanitization middleware
public class InputSanitizationMiddleware
{
    private readonly RequestDelegate _next;
    
    public async Task InvokeAsync(HttpContext context)
    {
        if (context.Request.HasFormContentType)
        {
            var form = await context.Request.ReadFormAsync();
            var sanitizedForm = new Dictionary<string, StringValues>();
            
            foreach (var item in form)
            {
                sanitizedForm[item.Key] = SanitizeInput(item.Value);
            }
            
            // Replace form with sanitized version
            context.Request.Form = new FormCollection(sanitizedForm);
        }
        
        await _next(context);
    }
    
    private string SanitizeInput(string input)
    {
        if (string.IsNullOrEmpty(input)) return input;
        
        // Remove potentially dangerous characters
        return Regex.Replace(input, @"[<>""'%;()&+]", "");
    }
}
```

## 7. XSS and CSRF Protection

### 7.1 XSS Prevention

```csharp
// Content Security Policy
public class CSPMiddleware
{
    private readonly RequestDelegate _next;
    
    public async Task InvokeAsync(HttpContext context)
    {
        context.Response.Headers.Add("Content-Security-Policy",
            "default-src 'self'; " +
            "script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com