# =============================================================================
# PORTFOLIO WEBSITE GENERATOR
# =============================================================================
# Asks questions in the terminal, writes
# portfolio.html with inline HTML/CSS, opens it in your browser.
# =============================================================================

# -----------------------------------------------------------------------------
# Imports — html.escape() keeps user text safe in HTML; os.path for full paths;
# webbrowser opens the generated file.
# -----------------------------------------------------------------------------
import html
import os
import webbrowser


# -----------------------------------------------------------------------------
# ask_questions()
# Prompts for name, bio, skills, projects (repeat until "n"), and contact.
# Returns one dict so build_html() receives everything in one place.
# -----------------------------------------------------------------------------
def ask_questions():
    print("\n=== Portfolio Website Generator ===\n")

    name = input("Your full name (as it should appear on the site): ").strip()
    bio = input("Short bio (what you study / what you build): ").strip()

    skills_line = input("Skills (comma-separated, e.g. Python, HTML, Git): ").strip()
    skills = [s.strip() for s in skills_line.split(",") if s.strip()]

    projects = []
    while True:
        more = input("Add a project? (y/n): ").strip().lower()
        if more == "n":
            break
        if more != "y":
            print("Please type y or n.")
            continue
        p_title = input("  Project title: ").strip()
        p_desc = input("  Project description: ").strip()
        p_link = input("  Project link (GitHub/demo URL, or leave blank): ").strip()
        projects.append({"title": p_title, "description": p_desc, "link": p_link})

    email = input("Contact email (shown on site): ").strip()
    github = input("GitHub profile URL (or leave blank): ").strip()
    linkedin = input("LinkedIn URL (or leave blank): ").strip()

    return {
        "name": name,
        "bio": bio,
        "skills": skills,
        "projects": projects,
        "email": email,
        "github": github,
        "linkedin": linkedin,
    }


# -----------------------------------------------------------------------------
# build_skills_html(skills)
# Builds HTML for skill badges (one per skill). Empty list → placeholder badge.
# -----------------------------------------------------------------------------
def build_skills_html(skills):
    if not skills:
        return '<span class="badge">Add skills next time</span>'
    parts = []
    for skill in skills:
        safe = html.escape(skill, quote=True)
        parts.append(f'<span class="badge">{safe}</span>')
    return "\n".join(parts)


# -----------------------------------------------------------------------------
# build_projects_html(projects)
# Builds HTML cards for each project; optional "View project" link if URL given.
# -----------------------------------------------------------------------------
def build_projects_html(projects):
    if not projects:
        return '<p class="muted">No projects listed yet — add some next time you run this.</p>'
    blocks = []
    for p in projects:
        title = html.escape(p.get("title", ""), quote=True)
        desc = html.escape(p.get("description", ""), quote=True)
        link = p.get("link", "").strip()
        link_btn = ""
        if link:
            safe_link = html.escape(link, quote=True)
            link_btn = f'<a class="btn" href="{safe_link}" target="_blank" rel="noreferrer">View project</a>'
        card = f"""
        <article class="card fade-in">
          <h3 class="card-title">{title}</h3>
          <p class="card-text">{desc}</p>
          {link_btn}
        </article>
        """.strip()
        blocks.append(card)
    return "\n".join(blocks)


# -----------------------------------------------------------------------------
# build_html(data)
# Escapes user fields, calls helpers for skills/projects, then one big f-string
# for the full page: Google Fonts link + inline <style> + sections Hero / Skills /
# Projects / Contact. Fonts load from the internet once; page works offline with
# fallback fonts.
# -----------------------------------------------------------------------------
def build_html(data):
    name = html.escape(data.get("name", ""), quote=True)
    bio = html.escape(data.get("bio", ""), quote=True)
    email = html.escape(data.get("email", ""), quote=True)
    safe_email_href = html.escape(data.get("email", ""), quote=True)
    gh = data.get("github", "").strip()
    li = data.get("linkedin", "").strip()

    skills_html = build_skills_html(data.get("skills", []))
    projects_html = build_projects_html(data.get("projects", []))

    github_html = ""
    if gh:
        gh_safe = html.escape(gh, quote=True)
        github_html = f'<a class="contact-link" href="{gh_safe}" target="_blank" rel="noreferrer">GitHub</a>'
    linkedin_html = ""
    if li:
        li_safe = html.escape(li, quote=True)
        linkedin_html = f'<a class="contact-link" href="{li_safe}" target="_blank" rel="noreferrer">LinkedIn</a>'

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{name} — Portfolio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: #0b1020;
      --card: #131b33;
      --text: #eaf0ff;
      --muted: #aab7de;
      --accent: #38bdf8;
      --accent2: #a78bfa;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: "Inter", Arial, sans-serif;
      background: linear-gradient(160deg, #0b1020 0%, #0f1730 100%);
      color: var(--text);
      line-height: 1.6;
      padding: 20px;
    }}
    .wrap {{ max-width: 900px; margin: 0 auto; }}
    .section {{ margin-top: 28px; }}
    .card {{
      background: var(--card);
      border: 1px solid rgba(255, 255, 255, 0.09);
      border-radius: 14px;
      padding: 18px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
    }}
    .hero h1 {{
      font-size: clamp(2rem, 4vw, 2.6rem);
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 8px;
    }}
    .hero p {{ color: var(--muted); }}
    h2 {{ font-size: 1.15rem; margin-bottom: 10px; }}
    .badges {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .badge {{
      background: rgba(56, 189, 248, 0.15);
      border: 1px solid rgba(56, 189, 248, 0.4);
      border-radius: 999px;
      padding: 6px 12px;
      font-size: 0.88rem;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 12px;
    }}
    .card-title {{ font-size: 1.05rem; margin-bottom: 6px; }}
    .card-text {{ color: var(--muted); margin-bottom: 10px; }}
    .btn {{
      display: inline-block;
      text-decoration: none;
      background: linear-gradient(135deg, var(--accent), #7dd3fc);
      color: #001017;
      font-weight: 700;
      font-size: 0.88rem;
      border-radius: 9px;
      padding: 8px 12px;
    }}
    .contact-links {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 8px; }}
    .contact-link {{ color: var(--accent); text-decoration: none; font-weight: 600; }}
    .contact-link:hover {{ text-decoration: underline; color: var(--accent2); }}
    .fade-in {{ animation: fadeIn .6s ease both; }}
    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (max-width: 600px) {{
      body {{ padding: 14px; }}
      .card {{ padding: 14px; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="card hero fade-in">
      <h1>{name}</h1>
      <p>{bio}</p>
    </header>

    <section class="section">
      <h2>Skills</h2>
      <div class="badges">
        {skills_html}
      </div>
    </section>

    <section class="section">
      <h2>Projects</h2>
      <div class="grid">
        {projects_html}
      </div>
    </section>

    <section class="section">
      <h2>Contact</h2>
      <div class="card">
        <p><strong>Email:</strong> <a class="contact-link" href="mailto:{safe_email_href}">{email}</a></p>
        <div class="contact-links">
          {github_html}
          {linkedin_html}
        </div>
      </div>
    </section>
  </div>
</body>
</html>
"""
    return page


# -----------------------------------------------------------------------------
# save_file(html_string)
def save_file(html_string):
    filename = "portfolio.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html_string)
    return os.path.abspath(filename)


def open_in_browser(file_path):
    normalized = file_path.replace("\\", "/")
    if not normalized.startswith("/"):
        url = "file:///" + normalized
    else:
        url = "file://" + normalized
    webbrowser.open(url)


# -----------------------------------------------------------------------------
# main()
# Runs the pipeline: collect answers → build HTML → save → open in browser.
# -----------------------------------------------------------------------------
def main():
    data = ask_questions()
    html_out = build_html(data)
    path = save_file(html_out)
    open_in_browser(path)
    print("\nDone! Opened:", path)


# -----------------------------------------------------------------------------
# Entry point — run main() only when this file is executed directly.
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    main()
