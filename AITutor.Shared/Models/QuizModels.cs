using System.Text.Json.Serialization;

namespace AITutor.Shared.Models
{
    public class QuizQuestion
    {
        public string Question { get; set; } = "";
        public List<string> Options { get; set; } = new();

        [JsonPropertyName("correctOptionIndex")]
        public int CorrectIndex { get; set; }
        
        public string Explanation { get; set; } = "";
        public string Difficulty { get; set; } = "";
        public string Topic { get; set; } = "";
    }

    public class QuizConfig
    {
        public string Difficulty { get; set; } = "Medium";
        public List<string> SelectedTopics { get; set; } = new();
    }

    public class QuizResult
    {
        public int TotalQuestions { get; set; }
        public int CorrectAnswers { get; set; }
        public List<QuizQuestion> IncorrectQuestions { get; set; } = new();
    }
}
