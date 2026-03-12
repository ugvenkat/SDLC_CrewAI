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