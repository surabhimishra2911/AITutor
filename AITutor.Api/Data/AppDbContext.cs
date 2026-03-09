using Microsoft.EntityFrameworkCore;
using AITutor.Api.Models;

namespace AITutor.Api.Data;

public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }

    public DbSet<StudentProfile> Profiles => Set<StudentProfile>();
    public DbSet<ProgressSnapshot> Progress => Set<ProgressSnapshot>();
    public DbSet<Board> Boards => Set<Board>();
    public DbSet<SyllabusEntry> Syllabus => Set<SyllabusEntry>();
    public DbSet<Topic> Topics => Set<Topic>();
    public DbSet<Content> Content => Set<Content>();


    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);
    }
}
