export const identity = {
  name: "Amir Salahshur",
  role: "Software Engineer · Full-stack & DevOps",
  description: "Software engineering across full-stack products, workflow automation, reliable infrastructure, and applied AI.",
  email: "amirsalahshur2@gmail.com",
  url: process.env.NEXT_PUBLIC_SITE_URL || "https://amirsalahshur.github.io/amirsalahshur",
  github: "https://github.com/amirsalahshur",
  linkedin: "https://linkedin.com/in/amirsalahshur",
  telegram: "https://t.me/Amir_salahshurr",
  x: "https://x.com/salahshur_amir",
};

export type Category = "Automation" | "Platforms" | "Infrastructure" | "Applied AI" | "Web";
export type Project = {
  id: string;
  title: string;
  category: Category;
  status: string;
  description: string;
  highlights: string[];
  stack: string[];
  url?: string;
  linkLabel?: string;
};

export const projects: Project[] = [
  {
    id: "workplace-automation", title: "Workplace automation assistant", category: "Automation",
    status: "2026 · Sandbox MVP",
    description: "A Telegram-based work assistant integrating task management, notifications, and a shared inbox with an existing project-management platform.",
    highlights: ["Event-driven notifications and task actions", "Role-aware workflows and Mini App interfaces", "Technical audit, acceptance testing and handover"],
    stack: ["n8n", "JavaScript", "Telegram Mini Apps", "ClickUp API", "Webhooks"]
  },
  {
    id: "industrial-optimization", title: "Industrial optimization framework", category: "Applied AI",
    status: "Research implementation",
    description: "A decision-support framework combining time-series forecasting with multi-objective optimization for steel production and supply-chain scenarios.",
    highlights: ["LSTM-based price forecasting", "NSGA-III cost, energy, emissions and quality trade-offs", "Sensitivity analysis and Pareto-front visualization"],
    stack: ["Python", "TensorFlow", "LSTM", "NSGA-III", "SQLite"]
  },
  {
    id: "iot-ingestion", title: "Event-driven IoT data service", category: "Platforms",
    status: "Service implementation",
    description: "A backend service for consuming device signals, managing stored data and serving analytics through a typed API.",
    highlights: ["RabbitMQ message ingestion and validation", "Caching, database storage and REST endpoints", "Health checks, retry logic and metrics"],
    stack: ["TypeScript", "Node.js", "RabbitMQ", "MongoDB", "Redis", "Prometheus"]
  },
  {
    id: "game-backend", title: "Multiplayer game platform", category: "Infrastructure",
    status: "Platform engineering",
    description: "Backend and deployment work for a browser-based multiplayer game integrated with Telegram.",
    highlights: ["Unity WebGL and a real-time game server", "Containerized infrastructure, proxy and data services", "Monitoring, backups and technical documentation"],
    stack: ["Nakama", "Unity WebGL", "Docker", "Nginx", "PostgreSQL", "Redis"]
  },
  {
    id: "content-migration", title: "Content-platform migration", category: "Web",
    status: "2026 · Migration & validation",
    description: "A content migration workstream focused on preserving existing public URLs while separating the presentation layer from content management.",
    highlights: ["URL mapping and migration verification", "Structured regression checks and rollback planning", "Evidence-led release review"],
    stack: ["Web architecture", "CMS integration", "SEO", "Test automation"]
  },
  {
    id: "ai-assistant", title: "AI assistant architecture", category: "Applied AI",
    status: "Prototype",
    description: "An exploration of modular AI assistant services for conversational memory, multilingual interaction and voice processing.",
    highlights: ["Polyglot service architecture", "Memory, language and speech components", "API orchestration and containerized development"],
    stack: ["Go", "Python", "Rust", "WebSockets", "Docker"]
  },
  {
    id: "test-automation", title: "Cross-browser test framework", category: "Automation",
    status: "Engineering project",
    description: "A TypeScript end-to-end testing framework built around reusable page objects, fixtures and browser automation.",
    highlights: ["Cross-browser and parallel execution", "Type-safe fixtures and test helpers", "Reports, traces and failure artifacts"],
    stack: ["Playwright", "TypeScript", "Node.js", "ESLint"]
  },
  {
    id: "routeros", title: "Network routing automation", category: "Infrastructure",
    status: "Public repository",
    description: "A MikroTik RouterOS split-tunneling configuration with automatic address-list refresh and documentation.",
    highlights: ["Destination-based traffic routing", "Scheduled IP list updates", "Installation and troubleshooting guides"],
    stack: ["RouterOS", "WireGuard", "DNS", "Networking"],
    url: "https://github.com/amirsalahshur/Auto-Update-iranian-ips", linkLabel: "View repository"
  },
  {
    id: "industrial-web", title: "Bilingual industrial product catalog", category: "Web",
    status: "Public repository",
    description: "A responsive product-oriented website with bilingual content and right-to-left layout support.",
    highlights: ["English and Persian interface", "Product-oriented content structure", "Responsive HTML, styling and search metadata"],
    stack: ["HTML", "CSS", "JavaScript", "i18n", "RTL"],
    url: "https://github.com/amirsalahshur/delta-products-website.html", linkLabel: "View repository"
  },
  {
    id: "bot-services", title: "Messaging and bot automation", category: "Automation",
    status: "Engineering projects",
    description: "Messaging automation services for event processing, channel monitoring and management interfaces.",
    highlights: ["Telegram API integration", "Configurable operations and logging", "Linux service deployment"],
    stack: ["Python", "Go", "Telegram API", "Linux", "systemd"]
  },
];

export const capabilities = [
  { title: "Full-stack engineering", tools: ["TypeScript", "JavaScript", "React", "Next.js", "Node.js", "Express", "REST APIs", "HTML / CSS"] },
  { title: "Backend & data systems", tools: ["Python", "Go", "SQL", "PostgreSQL", "MongoDB", "Redis", "RabbitMQ", "WebSockets"] },
  { title: "DevOps & networking", tools: ["Linux", "Docker", "Docker Compose", "Nginx", "Git", "GitHub Actions", "Prometheus", "Grafana", "RouterOS"] },
  { title: "Automation & applied AI", tools: ["n8n", "ClickUp API", "Telegram Bot API", "Playwright", "TensorFlow", "LSTM", "NSGA-III", "Agent workflows"] },
];

export const experience = [
  {
    period: "2026", title: "Software delivery & workflow automation",
    context: "Team and product engineering",
    bullets: [
      "Worked on project-management integrations, a Telegram work-assistant MVP, and content migration validation.",
      "Translated requirements into auditable deliverables, with technical documentation, regression evidence and handover materials.",
      "Focused on permission-aware integrations, practical product workflows and reproducible verification.",
      "Developed structured agent-assisted delivery workflows, knowledge handovers, reusable skills and automated work reporting."
    ]
  },
  {
    period: "Independent work", title: "Full-stack development & infrastructure",
    context: "Project-based engineering",
    bullets: [
      "Developed and documented web applications, APIs, bot services, event-driven backends and deployment tooling.",
      "Worked with containerized services, reverse proxies, databases, routing automation, monitoring and operational runbooks.",
      "Explored game-platform architecture, applied machine learning and multi-objective industrial optimization."
    ]
  }
];
