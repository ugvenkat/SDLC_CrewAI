# Comprehensive Performance Engineering Plan for Online Bookstore

## 1. Performance Requirements and SLAs

### 1.1 Response Time SLAs
```
- Homepage Load: < 2 seconds (95th percentile)
- Search Results: < 1.5 seconds (95th percentile)
- Product Details: < 1 second (95th percentile)
- Add to Cart: < 500ms (95th percentile)
- Checkout Process: < 3 seconds per step (95th percentile)
- Payment Processing: < 5 seconds (95th percentile)
- Login/Registration: < 2 seconds (95th percentile)
- Admin Operations: < 3 seconds (95th percentile)
```

### 1.2 Throughput Requirements
```
- Concurrent Users: 10,000 peak
- Requests per Second: 5,000 RPS
- Search Queries: 2,000 QPS
- Transactions per Hour: 1,000 TPH
- Database Connections: 500 concurrent
```

### 1.3 Availability and Reliability
```
- System Uptime: 99.9% (8.76 hours downtime/year)
- Database Availability: 99.95%
- Payment Gateway: 99.99%
- Recovery Time Objective (RTO): 15 minutes
- Recovery Point Objective (RPO): 5 minutes
```

### 1.4 Resource Utilization Targets
```
- CPU Utilization: < 70% average, < 85% peak
- Memory Utilization: < 80% average, < 90% peak
- Database CPU: < 60% average, < 75% peak
- Network Bandwidth: < 70% of available capacity
```

## 2. Performance Architecture

### 2.1 High-Level Architecture Diagram
```
[CDN] → [Load Balancer] → [Web Tier (React)] 
                       → [API Gateway] → [App Tier (.NET)] → [Cache (Redis)] 
                                                          → [Database (SQL Server)]
                                                          → [Search Engine (Elasticsearch)]
                                                          → [Message Queue (RabbitMQ)]
```

### 2.2 Component Architecture Details

#### 2.2.1 Frontend Architecture
```typescript
// React Performance Architecture
interface PerformanceConfig {
  lazyLoading: boolean;
  codesplitting: boolean;
  bundleOptimization: boolean;
  imageOptimization: boolean;
  serviceWorker: boolean;
}

const performanceConfig: PerformanceConfig = {
  lazyLoading: true,
  codesplitting: true,
  bundleOptimization: true,
  imageOptimization: true,
  serviceWorker: true
};
```

#### 2.2.2 Backend Architecture
```csharp
// .NET Performance Configuration
public class PerformanceConfiguration
{
    public int MaxConcurrentRequests { get; set; } = 1000;
    public int ConnectionPoolSize { get; set; } = 100;
    public int CacheExpirationMinutes { get; set; } = 30;
    public int QueryTimeoutSeconds { get; set; } = 30;
    public bool EnableResponseCompression { get; set; } = true;
    public bool EnableOutputCaching { get; set; } = true;
}
```

### 2.3 Scalability Patterns
```
- Horizontal Scaling: Auto-scaling groups for web and API tiers
- Vertical Scaling: Database and cache tier scaling
- Database Sharding: By user ID for order history
- Read Replicas: For search and catalog operations
- Microservices: User, Catalog, Order, Payment services
```

## 3. Caching Strategy

### 3.1 Multi-Layer Caching Architecture

#### 3.1.1 Browser Caching Configuration
```javascript
// Service Worker for Browser Caching
const CACHE_NAME = 'bookstore-v1';
const urlsToCache = [
  '/',
  '/static/css/main.css',
  '/static/js/main.js',
  '/images/book-covers/',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(urlsToCache))
  );
});

// Cache Strategy Configuration
const cacheStrategies = {
  static: 'cache-first',      // CSS, JS, Images
  api: 'network-first',       // API calls
  catalog: 'stale-while-revalidate', // Book catalog
  user: 'network-only'        // User-specific data
};
```

#### 3.1.2 CDN Configuration
```yaml
# CloudFront CDN Configuration
CDN_Config:
  Origins:
    - Domain: bookstore-api.com
      PathPatterns:
        - "/images/*": 
            TTL: 86400  # 24 hours
            Compress: true
        - "/static/*":
            TTL: 31536000  # 1 year
            Compress: true
        - "/api/books/*":
            TTL: 3600  # 1 hour
            Compress: true
  Behaviors:
    - ViewerProtocolPolicy: redirect-to-https
    - AllowedMethods: [GET, HEAD, OPTIONS, PUT, POST, PATCH, DELETE]
    - CachedMethods: [GET, HEAD, OPTIONS]
```

#### 3.1.3 Redis Caching Strategy
```csharp
// Redis Caching Implementation
public class RedisCacheService
{
    private readonly IDatabase _database;
    
    public async Task<T> GetAsync<T>(string key)
    {
        var value = await _database.StringGetAsync(key);
        return value.HasValue ? JsonSerializer.Deserialize<T>(value) : default(T);
    }
    
    public async Task SetAsync<T>(string key, T value, TimeSpan? expiry = null)
    {
        var serializedValue = JsonSerializer.Serialize(value);
        await _database.StringSetAsync(key, serializedValue, expiry);
    }
}

// Cache Key Strategies
public static class CacheKeys
{
    public static string BookDetails(int bookId) => $"book:details:{bookId}";
    public static string BookSearch(string query, int page) => $"search:{query}:{page}";
    public static string UserCart(int userId) => $"cart:{userId}";
    public static string CategoryBooks(int categoryId, int page) => $"category:{categoryId}:{page}";
    public static string PopularBooks() => "books:popular";
}

// Cache Expiration Strategy
public static class CacheExpiration
{
    public static TimeSpan BookDetails = TimeSpan.FromHours(2);
    public static TimeSpan SearchResults = TimeSpan.FromMinutes(30);
    public static TimeSpan UserCart = TimeSpan.FromHours(24);
    public static TimeSpan PopularBooks = TimeSpan.FromHours(6);
    public static TimeSpan UserSession = TimeSpan.FromMinutes(30);
}
```

#### 3.1.4 Application-Level Caching
```csharp
// Memory Cache Configuration
services.AddMemoryCache(options =>
{
    options.SizeLimit = 1000;
    options.CompactionPercentage = 0.25;
});

// Output Caching for API Endpoints
[ResponseCache(Duration = 3600, VaryByQueryKeys = new[] { "category", "page" })]
public async Task<IActionResult> GetBooks(int category, int page)
{
    // Implementation
}

// Distributed Cache for Session State
services.AddStackExchangeRedisCache(options =>
{
    options.Configuration = "localhost:6379";
    options.InstanceName = "BookstoreSession";
});
```

## 4. Database Query Optimization Guide

### 4.1 Index Strategy
```sql
-- Primary Indexes for Books Table
CREATE NONCLUSTERED INDEX IX_Books_Title ON Books (Title) INCLUDE (Author, Price, StockQuantity);
CREATE NONCLUSTERED INDEX IX_Books_Author ON Books (Author) INCLUDE (Title, Price, StockQuantity);
CREATE NONCLUSTERED INDEX IX_Books_ISBN ON Books (ISBN) INCLUDE (Title, Author, Price);
CREATE NONCLUSTERED INDEX IX_Books_Category ON Books (CategoryId) INCLUDE (Title, Author, Price);
CREATE NONCLUSTERED INDEX IX_Books_Price ON Books (Price) INCLUDE (Title, Author);

-- Composite Indexes for Search
CREATE NONCLUSTERED INDEX IX_Books_Search ON Books (CategoryId, Price) INCLUDE (Title, Author, ISBN);
CREATE NONCLUSTERED INDEX IX_Books_Availability ON Books (StockQuantity, IsActive) INCLUDE (Title, Price);

-- Orders Table Indexes
CREATE NONCLUSTERED INDEX IX_Orders_UserId_Date ON Orders (UserId, OrderDate DESC);
CREATE NONCLUSTERED INDEX IX_Orders_Status ON Orders (OrderStatus) INCLUDE (OrderDate, TotalAmount);

-- User Table Indexes
CREATE NONCLUSTERED INDEX IX_Users_Email ON Users (Email);
CREATE NONCLUSTERED INDEX IX_Users_Username ON Users (Username);
```

### 4.2 Query Optimization Patterns
```csharp
// Optimized Book Search Query
public async Task<PagedResult<Book>> SearchBooksAsync(SearchCriteria criteria)
{
    var query = @"
        WITH BookSearch AS (
            SELECT 
                b.Id, b.Title, b.Author, b.Price, b.StockQuantity,
                ROW_NUMBER() OVER (ORDER BY 
                    CASE WHEN @SortBy = 'title' THEN b.Title END,
                    CASE WHEN @SortBy = 'price' THEN b.Price END,
                    CASE WHEN @SortBy = 'author' THEN b.Author END
                ) as RowNum
            FROM Books b WITH (NOLOCK)
            WHERE (@Title IS NULL OR b.Title LIKE '%' + @Title + '%')
                AND (@Author IS NULL OR b.Author LIKE '%' + @Author + '%')
                AND (@CategoryId IS NULL OR b.CategoryId = @CategoryId)
                AND (@MinPrice IS NULL OR b.Price >= @MinPrice)
                AND (@MaxPrice IS NULL OR b.Price <= @MaxPrice)
                AND b.IsActive = 1
                AND b.StockQuantity > 0
        )
        SELECT * FROM BookSearch 
        WHERE RowNum BETWEEN @Offset + 1 AND @Offset + @PageSize;
        
        SELECT COUNT(*) FROM Books b WITH (NOLOCK)
        WHERE (@Title IS NULL OR b.Title LIKE '%' + @Title + '%')
            AND (@Author IS NULL OR b.Author LIKE '%' + @Author + '%')
            AND (@CategoryId IS NULL OR b.CategoryId = @CategoryId)
            AND (@MinPrice IS NULL OR b.Price >= @MinPrice)
            AND (@MaxPrice IS NULL OR b.Price <= @MaxPrice)
            AND b.IsActive = 1
            AND b.StockQuantity > 0;";
    
    // Execute with parameters
}

// Optimized Order History Query
public async Task<List<Order>> GetUserOrderHistoryAsync(int userId, int page, int pageSize)
{
    var query = @"
        SELECT o.Id, o.OrderDate, o.TotalAmount, o.OrderStatus,
               oi.BookId, oi.Quantity, oi.UnitPrice,
               b.Title, b.Author
        FROM Orders o WITH (NOLOCK)
        INNER JOIN OrderItems oi WITH (NOLOCK) ON o.Id = oi.OrderId
        INNER JOIN Books b WITH (NOLOCK) ON oi.BookId = b.Id
        WHERE o.UserId = @UserId
        ORDER BY o.OrderDate DESC
        OFFSET @Offset ROWS FETCH NEXT @PageSize ROWS ONLY";
    
    // Execute query
}
```

### 4.3 Connection Pool Optimization
```csharp
// Connection String Optimization
public class DatabaseConfiguration
{
    public string ConnectionString { get; set; } = 
        "Server=localhost;Database=Bookstore;" +
        "Integrated Security=true;" +
        "MultipleActiveResultSets=true;" +
        "Connection Timeout=30;" +
        "Command Timeout=30;" +
        "Max Pool Size=100;" +
        "Min Pool Size=10;" +
        "Pooling=true;" +
        "Application Name=BookstoreAPI;";
}

// Entity Framework Optimization
services.AddDbContext<BookstoreContext>(options =>
{
    options.UseSqlServer(connectionString, sqlOptions =>
    {
        sqlOptions.CommandTimeout(30);
        sqlOptions.EnableRetryOnFailure(3);
    });
    options.EnableSensitiveDataLogging(false);
    options.EnableServiceProviderCaching();
    options.EnableDetailedErrors(false);
});
```

## 5. API Response Time Optimization

### 5.1 API Performance Middleware
```csharp
// Performance Monitoring Middleware
public class PerformanceMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<PerformanceMiddleware> _logger;

    public async Task InvokeAsync(HttpContext context)
    {
        var stopwatch = Stopwatch.StartNew();
        
        await _next(context);
        
        stopwatch.Stop();
        var responseTime = stopwatch.ElapsedMilliseconds;
        
        if (responseTime > 1000) // Log slow requests
        {
            _logger.LogWarning("Slow request: {Path} took {ResponseTime}ms", 
                context.Request.Path, responseTime);
        }
        
        context.Response.Headers.Add("X-Response-Time", responseTime.ToString());
    }
}

// Response Compression
services.AddResponseCompression(options =>
{
    options.EnableForHttps = true;
    options.Providers.Add<GzipCompressionProvider>();
    options.Providers.Add<BrotliCompressionProvider>();
});

services.Configure<GzipCompressionProviderOptions>(options =>
{
    options.Level = CompressionLevel.Optimal;
});
```

### 5.2 Async/Await Optimization
```csharp
// Optimized Controller Methods
[ApiController]
[Route("api/[controller]")]
public class BooksController : ControllerBase
{
    private readonly IBookService _bookService;
    private readonly IMemoryCache _cache;

    [HttpGet]
    [ResponseCache(Duration = 300, VaryByQueryKeys = new[] { "page", "category" })]
    public async Task<ActionResult<PagedResult<BookDto>>> GetBooks(
        [FromQuery] int page = 1, 
        [FromQuery] int pageSize = 20,
        [FromQuery] int? category = null)
    {
        var cacheKey = $"books_{page}_{pageSize}_{category}";
        
        if (_cache.TryGetValue(cacheKey, out PagedResult<BookDto> cachedResult))
        {
            return Ok(cachedResult);
        }

        var result = await _bookService.GetBooksAsync(page, pageSize, category);
        
        _cache.Set(cacheKey, result, TimeSpan.FromMinutes(5));
        
        return Ok(result);
    }

    [HttpGet("search")]
    public async Task<ActionResult<PagedResult<BookDto>>> SearchBooks(
        [FromQuery] SearchRequest request)
    {
        var result = await _bookService.SearchBooksAsync(request);
        return Ok(result);
    }
}

// Parallel Processing for Complex Operations
public async Task<OrderSummary> ProcessOrderAsync(CreateOrderRequest request)
{
    var tasks = new List<Task>
    {
        ValidateInventoryAsync(request.Items),
        CalculateTaxAsync(request),
        ProcessPaymentAsync(request.Payment),
        SendConfirmationEmailAsync(request.UserId)
    };

    await Task.WhenAll(tasks);
    
    return await CreateOrderAsync(request);
}
```

### 5.3 API Rate Limiting
```csharp
// Rate Limiting Configuration
services.AddRateLimiter(options =>
{
    options.GlobalLimiter = PartitionedRateLimiter.Create<HttpContext, string>(
        httpContext => RateLimitPartition.GetFixedWindowLimiter(
            partitionKey: httpContext.User.Identity?.Name ?? httpContext.Request.Headers.Host.ToString(),
            factory: partition => new FixedWindowRateLimiterOptions
            {
                AutoReplenishment = true,
                PermitLimit = 100,
                Window = TimeSpan.FromMinutes(1)
            }));
    
    options.OnRejected = async (context, token) =>
    {
        context.HttpContext.Response.StatusCode = 429;
        await context.HttpContext.Response.WriteAsync("Too many requests", token);
    };
});
```

## 6. Frontend Performance Optimization

### 6.1 React Performance Configuration
```typescript
// Webpack Bundle Optimization
const webpackConfig = {
  optimization: {
    splitChunks: {
      chunks: 'all',
      cacheGroups: {
        vendor: {
          test: /[\\/]node_modules[\\/]/,
          name: 'vendors',
          chunks: 'all',
        },
        common: {
          name: 'common',
          minChunks: 2,
          chunks: 'all',
          enforce: true,
        },
      },
    },
    usedExports: true,
    sideEffects: false,
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'),
    },
  },
};

// Code Splitting Implementation
const BookDetails = lazy(() => import('./components/BookDetails'));
const ShoppingCart = lazy(() => import('./components/ShoppingCart'));
const OrderHistory = lazy(() => import('./components/OrderHistory'));

function App() {
  return (
    <Router>
      <Suspense fallback={<LoadingSpinner />}>
        <Routes>
          <Route path="/book/:id" element={<BookDetails />} />
          <Route path="/cart" element={<ShoppingCart />} />
          <Route path="/orders" element={<OrderHistory />} />
        </Routes>
      </Suspense>
    </Router>
  );
}
```

### 6.2 Component Optimization
```typescript
// Memoized Components
const BookCard = memo(({ book }: { book: Book }) => {
  return (
    <div className="book-card">
      <img 
        src={book.imageUrl} 
        alt={book.title}
        loading="lazy"
        width="200"
        height="300"
      />
      <h3>{book.title}</h3>
      <p>{book.author}</p>
      <span>${book.price}</span>
    </div>
  );
});

// Virtual Scrolling for Large Lists
const VirtualizedBookList = ({ books }: { books: Book[] }) => {
  const rowRenderer = ({ index, key, style }: any) => (
    <div key={key} style={style}>
      <BookCard book={books[index]} />
    </div>
  );

  return (
    <AutoSizer>
      {({ height, width }) => (
        <List
          height={height}
          width={width}
          rowCount={books.length}
          rowHeight={350}
          rowRenderer={rowRenderer}
        />
      )}
    </AutoSizer>
  );
};

// Optimized Search with Debouncing
const useDebounce = (value: string, delay: number) => {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delay);

    return () => {
      clearTimeout(handler);
    };
  }, [value, delay]);

  return debouncedValue;
};

const SearchComponent = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const debouncedSearchTerm = useDebounce(searchTerm, 300);

  useEffect(() => {
    if (debouncedSearchTerm) {
      searchBooks(debouncedSearchTerm);
    }
  }, [debouncedSearchTerm]);

  return (
    <input
      type="text"
      value={searchTerm}
      onChange={(e) => setSearchTerm(e.target.value)}
      placeholder="Search books..."
    />
  );
};
```

### 6.3 Image Optimization
```typescript
// Progressive Image Loading
const ProgressiveImage = ({ src, placeholder, alt }: ImageProps) => {
  const [imageSrc, setImageSrc] = useState(placeholder);
  const [imageRef, setImageRef] = useState<HTMLImageElement>();

  useEffect(() => {
    const img = new Image();
    img.src = src;
    img.onload = () => {
      setImageSrc(src);
    };
    setImageRef(img);
  }, [src]);

  return (
    <img
      src={imageSrc}
      alt={alt}
      loading="lazy"
      style={{
        filter: imageSrc === placeholder ? 'blur(5px)' : 'none',
        transition: 'filter 0.3s',
      }}
    />
  );
};

// Image CDN Integration
const getOptimizedImageUrl = (originalUrl: string, width: number, height: number) => {
  return `https://cdn.bookstore.com/images/${originalUrl}?w=${width}&h=${height}&q=80&f=webp`;
};
```

## 7. Load Testing Scenarios and Scripts

### 7.1 JMeter Load Testing Scripts

#### 7.1.1 User Registration and Login Test
```xml
<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testclass="TestPlan" testname="Bookstore Load Test">
      <elementProp name="TestPlan.arguments" elementType="Arguments" guiclass="ArgumentsPanel">
        <collectionProp name="Arguments.arguments"/>
      </elementProp>
      <stringProp name="TestPlan.user_define_classpath"></stringProp>
      <boolProp name="TestPlan.serialize_threadgroups">false</boolProp>
      <boolProp name="TestPlan.functional_mode">false</boolProp>
    </TestPlan>
    
    <hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="User Registration">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <stringProp name="LoopController.loops">1</stringProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">100</stringProp>
        <stringProp name="ThreadGroup.ramp_time">60</stringProp>
      </ThreadGroup>
      
      <hashTree>
        <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="Register User">
          <elementProp name="HTTPsampler.Arguments" elementType="Arguments">
            <collectionProp name="Arguments.arguments">
              <elementProp name="" elementType="HTTPArgument">
                <boolProp name="HTTPArgument.always_encode">false</boolProp>
                <stringProp name="Argument.value">{"email":"user${__threadNum}@test.com","password":"Test123!","firstName":"Test","lastName":"User"}</stringProp>
                <stringProp name="Argument.metadata">=</stringProp>
              </elementProp>
            </collectionProp>
          </elementProp>
          <stringProp name="HTTPSampler.domain">localhost</stringProp>
          <stringProp name="HTTPSampler.port">5000</stringProp>
          <stringProp name="HTTPSampler.path">/api/auth/register</stringProp>
          <stringProp name="HTTPSampler.method">POST</stringProp>
        </HTTPSamplerProxy>
      </hashTree>
    </hashTree>
  </hashTree>
</jmeterTestPlan>
```

#### 7.1.2 Book Search Load Test
```javascript
// K6 Load Testing Script
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

export let errorRate = new Rate('errors');

export let options = {
  stages: [
    { duration: '2m', target: 100 }, // Ramp up
    { duration: '5m', target: 100 }, // Stay at 100 users
    { duration: '2m', target: 200 }, // Ramp up to 200 users
    { duration: '5m', target: 200 }, // Stay at 200 users
    { duration: '2m', target: 0 },   // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<1500'], // 95% of requests under 1.5s
    http_req_failed: ['rate<0.1'],     // Error rate under 10%
    errors: ['rate<0.1'],
  },
};

const BASE_URL = 'http://localhost:5000/api';

export default function () {
  // Search books
  let searchResponse = http.get(`${BASE_URL}/books/search?q=javascript&page=1`);
  check(searchResponse, {
    'search status is 200': (r) => r.status === 200,
    'search response time < 1500ms': (r) => r.timings.duration < 1500,
  }) || errorRate.add(1);

  sleep(1);

  // Get book details
  if (searchResponse.status === 200) {
    let books = JSON.parse(searchResponse.body).data;
    if (books.length > 0) {
      let bookId = books[0].id;
      let detailResponse = http.get(`${BASE_URL}/books/${bookId}`);
      check(detailResponse, {
        'detail status is 200': (r) => r.status === 200,
        'detail response time < 1000ms': (r) => r.timings.duration < 1000,
      }) || errorRate.add(1);
    }
  }

  sleep(2);
}
```

### 7.2 Stress Testing Scenarios
```javascript
// Stress Test Configuration
export let stressTestOptions = {
  stages: [
    { duration: '5m', target: 500 },   // Ramp up to normal load
    { duration: '10m', target: 500 },  // Stay at normal load
    { duration: '5m', target: 1000 },  // Ramp up to high load
    { duration: '10m', target: 1000 }, // Stay at high load
    { duration: '5m', target: 2000 },  // Ramp up to stress load
    { duration: '10m', target: 2000 }, // Stay at stress load
    { duration: '5m', target: 0 },     // Ramp down
  ],
  thresholds: {
    http_req_duration: ['p(95)<3000'], // Relaxed threshold for stress test
    http_req_failed: ['rate<0.2'],     // Allow higher error rate
  },
};

// Shopping Cart Load Test
export function shoppingCartTest() {
  let loginResponse = http.post(`${BASE_URL}/auth/login`, {
    email: `user${Math.floor(Math.random() * 1000)}@test.com`,
    password: 'Test123!'
  });

  if (loginResponse.status === 200) {
    let token = JSON.parse(loginResponse.body).token;
    let headers = { 'Authorization': `Bearer ${token}` };

    // Add items to cart
    for (let i = 0; i < 3; i++) {
      let addToCartResponse = http.post(`${BASE_URL}/cart/add`, {
        bookId: Math.floor(Math.random() * 100) + 1,
        quantity: Math.floor(Math.random() * 3) + 1
      }, { headers });

      check(addToCartResponse, {
        'add to cart status is 200': (r) => r.status === 200,
      });

      sleep(0.5);
    }

    // Get cart contents
    let cartResponse = http.get(`${BASE_URL}/cart`, { headers });
    check(cartResponse, {
      'get cart status is 200': (r) => r.status === 200,
    });

    // Checkout process
    let checkoutResponse = http.post(`${BASE_URL}/orders/checkout`, {
      paymentMethod: 'credit_card',
      shippingAddress: {
        street: '123 Test St',
        city: 'Test City',
        zipCode: '12345'
      }
    }, { headers });

    check(checkoutResponse, {
      'checkout status is 200': (r) => r.status === 200,
      'checkout response time < 5000ms': (r) => r.timings.duration < 5000,
    });
  }

  sleep(3);
}
```

## 8. Performance Monitoring Setup

### 8.1 Application Performance Monitoring
```csharp
// Application Insights Configuration
services.AddApplicationInsightsTelemetry(options =>
{
    options.ConnectionString = "InstrumentationKey=your-key";
    options.EnableAdaptiveSampling = true;
    options.EnableQuickPulseMetricStream = true;
});

// Custom Performance Counters
public class PerformanceMetrics
{
    private readonly IMetrics _metrics;
    private readonly Counter<long> _requestCounter;
    private readonly Histogram<double> _requestDuration;

    public PerformanceMetrics(IMetrics metrics)
    {
        _metrics = metrics;
        _requestCounter = _metrics.CreateCounter<long>("bookstore_requests_total");
        _requestDuration = _metrics.CreateHistogram<double>("bookstore_request_duration");
    }

    public void RecordRequest(string endpoint, double duration, string status)
    {
        _requestCounter.Add(1, new("endpoint", endpoint), new("status", status));
        _requestDuration.Record(duration, new("endpoint", endpoint));
    }
}

// Health Checks Configuration
services.AddHealthChecks()
    .AddSqlServer(connectionString, name: "database")
    .AddRedis(redisConnectionString, name: "redis")
    .AddUrlGroup(new Uri("https://payment-gateway.com/health"), name: "payment-gateway")
    .AddCheck<CustomHealthCheck>("custom-check");
```

### 8.2 Database Performance Monitoring
```sql
-- SQL Server Performance Monitoring Queries
-- Query to monitor slow queries
SELECT 
    qs.sql_handle,
    qs.execution_count,
    qs.total_elapsed_time / qs.execution_count AS avg_elapsed_time,
    qs.total_cpu_time / qs.execution_count AS avg_cpu_time,
    qs.total_logical_reads / qs.execution_count AS avg_logical_reads,
    st.text
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) st
WHERE qs.total_elapsed_time / qs.execution_count > 1000000 -- Queries taking more than 1 second
ORDER BY avg_elapsed_time DESC;

-- Index usage statistics
SELECT 
    i.name AS IndexName,
    s.user_seeks,
    s.user_scans,
    s.user_lookups,
    s.user_updates,
    s.last_user_seek,
    s.last_user_scan,
    s.last_user