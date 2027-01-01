
import "./SkillCategoryPanel.css";

const categoryColors = [
  "violet",
  "cyan",
  "blue",
  "pink",
  "green",
  "orange",
];

function SkillCategoryPanel({ categorizedSkills }) {
  if (!categorizedSkills || typeof categorizedSkills !== "object") {
    return (
      <section className="glass-panel category-panel">
        <div className="panel-heading">
          <div>
            <span className="section-eyebrow">SKILL INTELLIGENCE</span>
            <h3>Skill category distribution</h3>
            <p>Analyze your skills by category.</p>
          </div>
        </div>

        <p className="category-empty">
          Upload and analyze your resume to see your skill categories.
        </p>
      </section>
    );
  }

  const categories = Object.entries(categorizedSkills)
    .filter(([, skills]) => Array.isArray(skills) && skills.length > 0);

  const totalSkills = categories.reduce(
    (total, [, skills]) => total + skills.length,
    0
  );

  return (
    <section className="glass-panel category-panel">
      <div className="panel-heading">
        <div>
          <span className="section-eyebrow">SKILL INTELLIGENCE</span>
          <h3>Skill category distribution</h3>
          <p>Understand how your skills are distributed.</p>
        </div>

        <div className="category-total">
          {totalSkills}
          <span>Total skills</span>
        </div>
      </div>

      {categories.length > 0 ? (
        <div className="category-list">
          {categories.map(([category, categorySkills], index) => {
            const percentage = totalSkills
              ? Math.round((categorySkills.length / totalSkills) * 100)
              : 0;

            const color =
              categoryColors[index % categoryColors.length];

            return (
              <div className="category-item" key={category}>
                <div className="category-info">
                  <div>
                    <h4>{category}</h4>
                    <span>
                      {categorySkills.length}{" "}
                      {categorySkills.length === 1 ? "skill" : "skills"}
                    </span>
                  </div>

                  <strong>{percentage}%</strong>
                </div>

                <div className="category-track">
                  <div
                    className={`category-fill ${color}`}
                    style={{ width: `${percentage}%` }}
                  />
                </div>

                <div className="category-tags">
                  {categorySkills.map((skill) => (
                    <span key={skill}>{skill}</span>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
      ) : (
        <p className="category-empty">
          No categorized skills were found in this resume.
        </p>
      )}
    </section>
  );
}

export default SkillCategoryPanel;
