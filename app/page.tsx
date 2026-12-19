import { FiArrowUpRight, FiArrowDown, FiGithub, FiLinkedin, FiMail, FiCode, FiServer, FiCpu, FiZap, FiCheckCircle } from "react-icons/fi";
import { identity, capabilities, experience, projects } from "@/data/portfolio";
import { ThemeToggle, PrintButton, ProjectGrid } from "@/components/PortfolioControls";

const focus = [
  { title: "Product engineering", text: "Web apps · APIs · data systems", Icon: FiCode },
  { title: "Workflow automation", text: "Integrations · bots · agent tools", Icon: FiZap },
  { title: "Systems & infrastructure", text: "Containers · networks · reliability", Icon: FiServer },
  { title: "Applied AI", text: "Forecasting · optimization · assistants", Icon: FiCpu },
];
const links = [
  { name: "GitHub", url: identity.github, Icon: FiGithub },
  { name: "LinkedIn", url: identity.linkedin, Icon: FiLinkedin },
  { name: "Email", url: "mailto:" + identity.email, Icon: FiMail },
];

export default function Home() {
  return (
    <>
      <div className="print-resume">
        <header className="resume-header">
          <h1>{identity.name}</h1>
          <p className="resume-role">{identity.role}</p>
          <p>{identity.email} · github.com/amirsalahshur · linkedin.com/in/amirsalahshur</p>
        </header>
        <p className="resume-summary">{identity.description} Focused on maintainable systems, evidence-led delivery and reliable operation.</p>
        <section>
          <h2>Engineering experience</h2>
          {experience.map(item => <article key={item.title}><h3>{item.title} <span>{item.period}</span></h3><ul>{item.bullets.map(bullet => <li key={bullet}>{bullet}</li>)}</ul></article>)}
        </section>
        <section>
          <h2>Technical toolkit</h2>
          <div className="resume-toolkit">{capabilities.map(group => <p key={group.title}><strong>{group.title}:</strong> {group.tools.join(", ")}</p>)}</div>
        </section>
        <section className="print-project-section">
          <h2>Selected projects — Amir Salahshur</h2>
          <div className="resume-projects">{projects.map(project => <article key={project.id}><h3>{project.title} <span>{project.status}</span></h3><p>{project.description}</p><p className="resume-stack">{project.stack.join(" · ")}</p></article>)}</div>
        </section>
      </div>
      <header className="site-header">
        <div className="shell header-inner">
          <a className="brand" href="#home" aria-label="Amir Salahshur home"><span className="monogram" aria-hidden="true">AS<span>.</span></span><span className="brand-name">Amir Salahshur</span></a>
          <nav aria-label="Main navigation">
            <a href="#work">Work</a><a href="#experience">Experience</a><a href="#skills">Skills</a><a href="#contact">Contact</a>
          </nav>
          <div className="header-actions"><ThemeToggle/><a className="header-contact" href="mailto:amirsalahshur2@gmail.com">Get in touch <FiArrowUpRight aria-hidden="true"/></a></div>
        </div>
      </header>
      <main id="main-content" className="portfolio-main">
        <section className="hero shell" id="home" aria-labelledby="hero-title">
          <div className="hero-copy">
            <p className="eyebrow"><span className="accent-square"/> Software Engineer</p>
            <h1 id="hero-title">Amir<br/><span>Salahshur.</span></h1>
            <p className="hero-lead">Building software.<br/>Engineering the systems behind it.</p>
            <p className="hero-description">Full-stack products, workflow automation, reliable infrastructure and applied AI. I connect product requirements with practical, maintainable technical solutions.</p>
            <div className="hero-actions"><a className="button button-primary" href="#work">Explore selected work <FiArrowDown aria-hidden="true"/></a><PrintButton/></div>
            <div className="social-links">{links.map(({ name, url, Icon }) => <a key={name} href={url} target={name === "Email" ? undefined : "_blank"} rel={name === "Email" ? undefined : "noopener noreferrer"}><Icon aria-hidden="true" size={17}/>{name}<FiArrowUpRight className="tiny-arrow" aria-hidden="true"/></a>)}</div>
          </div>
          <aside className="focus-panel" aria-label="Engineering disciplines">
            <div className="panel-heading"><span className="panel-label">Engineering disciplines</span><span className="panel-dot" aria-hidden="true"/></div>
            <div className="focus-list">
              {focus.map(({ title, text, Icon }) => <div className="focus-item" key={title}><div className="focus-icon"><Icon size={23} aria-hidden="true"/></div><div><h2>{title}</h2><p>{text}</p></div></div>)}
            </div>
            <div className="panel-footer"><FiCheckCircle aria-hidden="true"/> Design · Build · Test · Document</div>
          </aside>
        </section>

        <section className="section shell" id="work" aria-labelledby="work-title">
          <div className="section-heading">
            <div><p className="eyebrow"><span className="accent-square"/> Portfolio</p><h2 id="work-title">Selected work</h2></div>
            <p>Projects spanning software products, automation, data, and infrastructure. Private client work is described without internal details.</p>
          </div>
          <ProjectGrid/>
          <div className="more-work"><a href={identity.github + "?tab=repositories"} target="_blank" rel="noopener noreferrer">Explore public repositories on GitHub <FiArrowUpRight aria-hidden="true"/></a></div>
        </section>

        <section className="section shell" id="experience" aria-labelledby="experience-title">
          <div className="section-heading"><div><p className="eyebrow"><span className="accent-square"/> Background</p><h2 id="experience-title">Engineering experience</h2></div><p>From implementation and deployment to testing, documentation, and delivery.</p></div>
          <div className="experience-list">
            {experience.map(item => <article className="experience-row" key={item.title}><div className="experience-period">{item.period}<span>{item.context}</span></div><div><h3>{item.title}</h3><ul>{item.bullets.map(bullet => <li key={bullet}>{bullet}</li>)}</ul></div></article>)}
          </div>
        </section>

        <section className="section shell" id="skills" aria-labelledby="skills-title">
          <div className="section-heading"><div><p className="eyebrow"><span className="accent-square"/> Capabilities</p><h2 id="skills-title">Technical toolkit</h2></div><p>Technologies reflected in my engineering projects and documentation.</p></div>
          <div className="skills-grid">
            {capabilities.map((group, i) => { const Icon = [FiCode, FiServer, FiServer, FiCpu][i]; return <article className="skill-card" key={group.title}><span className="skill-icon"><Icon size={21} aria-hidden="true"/></span><h3>{group.title}</h3><div className="tags">{group.tools.map(tool => <span key={tool}>{tool}</span>)}</div></article>; })}
          </div>
        </section>

        <section className="shell contact" id="contact" aria-labelledby="contact-title">
          <div className="contact-panel">
            <div><p className="eyebrow"><span className="accent-square"/> Contact</p><h2 id="contact-title">Let’s build<br/>something useful.</h2><p>For software projects, engineering collaborations, and technical discussions.</p></div>
            <div className="contact-actions"><a className="button button-primary" href={"mailto:" + identity.email}><FiMail aria-hidden="true"/> Send an email <FiArrowUpRight aria-hidden="true"/></a><a className="email-address" href={"mailto:" + identity.email}>{identity.email}</a><div className="contact-social"><a href={identity.linkedin} target="_blank" rel="noopener noreferrer">LinkedIn <FiArrowUpRight aria-hidden="true"/></a><a href={identity.github} target="_blank" rel="noopener noreferrer">GitHub <FiArrowUpRight aria-hidden="true"/></a><a href={identity.telegram} target="_blank" rel="noopener noreferrer">Telegram <FiArrowUpRight aria-hidden="true"/></a></div></div>
          </div>
        </section>
      </main>
      <footer className="site-footer shell"><span>© {new Date().getFullYear()} Amir Salahshur</span><a href="#home">Back to top <FiArrowUpRight aria-hidden="true"/></a></footer>
    </>
  );
}
