
import {
  BrainCircuit,
  Clock3,
  CheckCircle2,
  Target,
  BookOpen,
  Sparkles,
  GraduationCap,
} from "lucide-react";

import "./CareerRoadmap.css";


function CareerRoadmap({
  recommendations = [],
  summary = {},
}) {
  const priorityOrder = {
    High: 1,
    Medium: 2,
    Low: 3,
  };

  const sortedRecommendations = [...recommendations].sort(
    (a, b) =>
      (priorityOrder[a.priority] || 4) -
      (priorityOrder[b.priority] || 4)
  );

  const highPriority =
    summary.high_priority_skills ??
    recommendations.filter(
      (item) => item.priority === "High"
    ).length;

  const mediumPriority =
    summary.medium_priority_skills ??
    recommendations.filter(
      (item) => item.priority === "Medium"
    ).length;

  const targetRole = summary.target_role || "Your target career";

  return (
    <section className="roadmap-page">

      {/* HEADER */}

      <div className="roadmap-header">

        <div>
          <span className="section-eyebrow">
            PERSONALIZED LEARNING PATH
          </span>

          <h2>Your Career Roadmap</h2>

          <p>
            A structured learning plan designed to help you
            become job-ready.
          </p>
        </div>

        <div className="roadmap-header-icon">
          <GraduationCap size={30} />
        </div>

      </div>


      {/* TARGET ROLE */}

      <div className="roadmap-target glass-panel">

        <div className="roadmap-target-icon">
          <Target size={23} />
        </div>

        <div>
          <span>YOUR TARGET CAREER</span>
          <h3>{targetRole}</h3>
          <p>Recommended based on your resume analysis</p>
        </div>

        <div className="roadmap-target-sparkle">
          <Sparkles size={20} />
        </div>

      </div>


      {/* SUMMARY CARDS */}

      <div className="roadmap-stats">

        <div className="roadmap-stat-card">
          <div className="roadmap-stat-icon violet-icon">
            <BookOpen size={20} />
          </div>

          <span>Total skills to learn</span>

          <strong>
            {summary.total_skills_to_learn ??
              recommendations.length}
          </strong>
        </div>


        <div className="roadmap-stat-card">
          <div className="roadmap-stat-icon pink-icon">
            <Target size={20} />
          </div>

          <span>High priority</span>

          <strong>{highPriority}</strong>
        </div>


        <div className="roadmap-stat-card">
          <div className="roadmap-stat-icon cyan-icon">
            <BrainCircuit size={20} />
          </div>

          <span>Medium priority</span>

          <strong>{mediumPriority}</strong>
        </div>

      </div>


      {/* LEARNING ROADMAP */}

      <div className="roadmap-section-heading">

        <div>
          <span className="section-eyebrow">
            YOUR LEARNING JOURNEY
          </span>

          <h3>Skills to develop</h3>
        </div>

        <span className="roadmap-count">
          {recommendations.length} learning steps
        </span>

      </div>


      {sortedRecommendations.length > 0 ? (

        <div className="roadmap-timeline">

          {sortedRecommendations.map((item, index) => {

            const priorityClass =
              item.priority?.toLowerCase().replace(/\s+/g, "-") ||
              "unknown";

            return (

              <div className="roadmap-step" key={`${item.skill}-${index}`}>

                <div className="roadmap-step-marker">
                  <span>{index + 1}</span>
                </div>


                <div className="roadmap-step-card glass-panel">

                  <div className="roadmap-step-top">

                    <div>
                      <span className="roadmap-step-label">
                        LEARNING STEP {String(index + 1).padStart(2, "0")}
                      </span>

                      <h3>{item.skill}</h3>
                    </div>

                    <span className={`priority-badge ${priorityClass}`}>
                      {item.priority}
                    </span>

                  </div>


                  <div className="roadmap-duration">
                    <Clock3 size={15} />
                    <span>Estimated duration:</span>
                    <strong>{item.duration}</strong>
                  </div>


                  <div className="roadmap-topics">

                    <div className="roadmap-topics-heading">
                      <BookOpen size={16} />
                      <strong>What you will learn</strong>
                    </div>

                    <p>{item.topics}</p>

                  </div>


                  <div className="roadmap-step-footer">
                    <span>
                      <CheckCircle2 size={15} />
                      Learning goal
                    </span>

                    <span>Not started</span>
                  </div>

                </div>

              </div>

            );

          })}

        </div>

      ) : (

        <div className="roadmap-empty glass-panel">

          <div className="roadmap-empty-icon">
            <CheckCircle2 size={30} />
          </div>

          <h3>No learning gaps found</h3>

          <p>
            Your current skills cover all the listed requirements
            for your best-matching role.
          </p>

        </div>

      )}

    </section>
  );
}


export default CareerRoadmap;
