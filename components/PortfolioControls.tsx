"use client";
import { useState } from "react";
import { useTheme } from "next-themes";
import { FiMoon, FiSun, FiPrinter, FiArrowUpRight, FiGrid, FiLayers, FiCode, FiCpu, FiServer, FiZap } from "react-icons/fi";
import { projects, type Category } from "@/data/portfolio";

export function ThemeToggle() {
  const { resolvedTheme, setTheme } = useTheme();
  return <button className="icon-button" aria-label="Toggle color theme" title="Toggle color theme" onClick={() => setTheme(resolvedTheme === "dark" ? "light" : "dark")}><FiMoon className="moon" size={18}/><FiSun className="sun" size={18}/></button>;
}

export function PrintButton() {
  return <button className="button button-secondary" onClick={() => window.print()}><FiPrinter aria-hidden="true"/> Print résumé</button>;
}

const categories: ("All" | Category)[] = ["All", "Automation", "Platforms", "Infrastructure", "Applied AI", "Web"];
const icons = { Automation: FiZap, Platforms: FiLayers, Infrastructure: FiServer, "Applied AI": FiCpu, Web: FiCode };

export function ProjectGrid() {
  const [filter, setFilter] = useState<"All" | Category>("All");
  const count = projects.filter(project => filter === "All" || project.category === filter).length;
  return (
    <>
      <div className="filters" role="group" aria-label="Filter selected work">
        {categories.map(category => <button key={category} aria-pressed={filter === category} className={filter === category ? "filter active" : "filter"} onClick={() => setFilter(category)}>{category === "All" && <FiGrid aria-hidden="true"/>}{category}</button>)}
      </div>
      <p className="result-count" aria-live="polite">{count} selected {count === 1 ? "project" : "projects"}</p>
      <div className="project-grid">
        {projects.map(project => {
          const Icon = icons[project.category];
          const filtered = filter !== "All" && project.category !== filter;
          return (
            <article key={project.id} className={"project-card" + (filtered ? " filtered-out" : "")} data-category={project.category}>
              <div className="project-head">
                <span className="project-icon"><Icon size={22} aria-hidden="true"/></span>
                <span className="project-status">{project.status}</span>
              </div>
              <p className="project-category">{project.category}</p>
              <h3>{project.title}</h3>
              <p className="project-description">{project.description}</p>
              <ul className="project-highlights">{project.highlights.map(item => <li key={item}>{item}</li>)}</ul>
              <div className="project-bottom">
                <div className="tags" aria-label="Technologies">{project.stack.map(tech => <span key={tech}>{tech}</span>)}</div>
                {project.url && <a className="project-link" href={project.url} target="_blank" rel="noopener noreferrer">{project.linkLabel || "Learn more"} <FiArrowUpRight aria-hidden="true" size={16}/></a>}
              </div>
            </article>
          );
        })}
      </div>
    </>
  );
}
