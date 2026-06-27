import os
import glob
import shutil
from datetime import datetime

# Configurations
BASE_URL = "https://www.aglawassociates.in"

NAV_LINKS = [
    {"name": "Home", "url": "/index.html"},
    {"name": "About Us", "url": "/about.html"},
    {"name": "Team", "url": "/team.html"},
    {"name": "Practice Areas", "url": "/practice-areas/index.html"},
    {"name": "Blog", "url": "/blog/index.html"},
    {"name": "Contact", "url": "/contact.html"},
]

def render_nav(current_path, prefix):
    nav_html = f'<nav class="navbar">\n  <div class="container">\n    <a href="{prefix}index.html" class="brand-logo"><span class="gold-text">A.G.</span> LAW ASSOCIATES</a>\n    <button class="mobile-menu-toggle" aria-label="Toggle menu">&#9776;</button>\n    <ul class="nav-links">\n'
    for link in NAV_LINKS:
        is_active = False
        if link['url'] == current_path or (link['url'] == '/index.html' and current_path == '/'):
            is_active = True
        elif link['url'] != '/index.html' and current_path.startswith(link['url'].replace('index.html', '')):
            is_active = True

        active_class = ' class="active"' if is_active else ''
        # Strip leading slash for relative links
        rel_url = link["url"].lstrip('/')
        nav_html += f'      <li><a href="{prefix}{rel_url}"{active_class}>{link["name"]}</a></li>\n'
    nav_html += '    </ul>\n  </div>\n</nav>'
    return nav_html

def render_footer(prefix):
    return f"""
<footer class="site-footer">
    <div class="container footer-content">
        <div class="footer-column">
            <h3>A.G. LAW ASSOCIATES</h3>
            <p>Advocates and Legal Consultants based in Prayagraj, Uttar Pradesh.</p>
            <div class="social-links">
                <a href="#" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
                <a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a>
                <a href="#" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
            </div>
        </div>
        <div class="footer-column">
            <h3>Quick Links</h3>
            <ul>
                <li><a href="{prefix}index.html">Home</a></li>
                <li><a href="{prefix}about.html">About Us</a></li>
                <li><a href="{prefix}team.html">Meet Our Team</a></li>
                <li><a href="{prefix}practice-areas/index.html">Practice Areas</a></li>
                <li><a href="{prefix}blog/index.html">Blog</a></li>
                <li><a href="{prefix}contact.html">Contact Us</a></li>
            </ul>
        </div>
        <div class="footer-column">
            <h3>Contact Info</h3>
            <p><i class="fas fa-map-marker-alt"></i> Lukarganj, Prayagraj, Uttar Pradesh</p>
            <p><i class="fas fa-phone-alt"></i> +91 9415348684</p>
            <p><i class="fas fa-envelope"></i> info@aglawassociates.in</p>
        </div>
    </div>
    <div class="footer-bottom">
        <div class="container">
            <p>&copy; 2024 A.G. Law Associates. All Rights Reserved.</p>
            <ul class="legal-links">
                <li><a href="{prefix}privacy-policy.html">Privacy Policy</a></li>
                <li><a href="{prefix}terms.html">Terms & Conditions</a></li>
                <li><a href="{prefix}disclaimer.html">Disclaimer</a></li>
            </ul>
        </div>
    </div>
</footer>
"""

def generate_html(page_data, output_path, current_url_path):
    title = page_data.get("title", "A.G. Law Associates")
    description = page_data.get("description", "Advocates and Legal Consultants in Prayagraj, UP.")
    content = page_data.get("content", "")
    schema = page_data.get("schema", "{}")
    canonical = BASE_URL + current_url_path

    depth = current_url_path.count('/') - 1
    if depth < 0:
        depth = 0
    prefix = "../" * depth if depth > 0 else "./"
    if current_url_path == "/index.html":
        prefix = "./"

    # Replace absolute paths in content with relative paths
    content = content.replace('href="/', f'href="{prefix}')
    content = content.replace('src="/', f'src="{prefix}')
    content = content.replace('url(\'/', f'url(\'{prefix}')
    content = content.replace('url("/', f'url("{prefix}')

    template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | A.G. Law Associates</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph Tags -->
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{BASE_URL}/images/og-image.jpg">

    <!-- Twitter Cards -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{BASE_URL}/images/twitter-image.jpg">

    <!-- Fonts and Icons -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <!-- Stylesheets -->
    <link rel="stylesheet" href="{prefix}css/styles.css">

    <!-- Favicon -->
    <link rel="icon" href="{prefix}images/favicon.ico" type="image/x-icon">

    <!-- Schema Markup -->
    <script type="application/ld+json">
    {schema}
    </script>
</head>
<body>
    <!-- BCI Disclaimer Modal -->
    <div id="bci-disclaimer-modal" class="disclaimer-modal">
        <div class="disclaimer-content">
            <h2>Disclaimer</h2>
            <p>According to the rules of the Bar Council of India, we are not permitted to solicit work or advertise. By clicking on the 'I Agree' below, the user acknowledges the following:</p>
            <p>There has been no advertisement, personal communication, solicitation, invitation, or inducement of any sort whatsoever from us or any of our members to solicit any work through this website.</p>
            <p>The user wishes to gain more information about us for their own information and use.</p>
            <p>The information about us is provided to the user only on their specific request. Any information obtained or materials downloaded from this website is completely at the user's volition, and any transmission, receipt, or use of this site does not create any lawyer-client relationship.</p>
            <button id="btn-agree" class="btn btn-primary">I Agree</button>
        </div>
    </div>

    <!-- Loading Animation -->
    <div id="loader" class="loader-container">
        <div class="spinner"></div>
    </div>

    <!-- Header -->
    <header class="site-header">
        <div class="top-bar">
            <div class="container top-bar-content">
                <div class="contact-info">
                    <span><i class="fas fa-phone-alt"></i> +91 9415348684</span>
                    <span><i class="fas fa-envelope"></i> info@aglawassociates.in</span>
                </div>
                <div class="office-hours">
                    <span><i class="fas fa-clock"></i> Mon-Sat: 9:00 AM - 7:00 PM</span>
                </div>
            </div>
        </div>
        {render_nav(current_url_path, prefix)}
    </header>

    <!-- Main Content -->
    <main>
        {content}
    </main>

    <!-- Footer -->
    {render_footer(prefix)}

    <!-- Scripts -->
    <script src="{prefix}js/main.js"></script>
</body>
</html>"""

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(template)

def generate_sitemap(urls, output_path):
    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n'
    sitemap_content += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'

    today = datetime.now().strftime("%Y-%m-%d")
    for url in urls:
        priority = "1.0" if url == "/index.html" else "0.8"
        sitemap_content += f'  <url>\n    <loc>{BASE_URL}{url}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{priority}</priority>\n  </url>\n'

    sitemap_content += '</urlset>'

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(sitemap_content)

def generate_robots(output_path):
    robots_content = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(robots_content)

def main():
    print("Building site...")

    pages_dir = "pages"
    output_dir = "."

    # ensure output directories
    os.makedirs(output_dir, exist_ok=True)

    # Process all html files in pages directory
    urls_for_sitemap = []

    for root, dirs, files in os.walk(pages_dir):
        for file in files:
            if file.endswith('.html'):
                input_path = os.path.join(root, file)
                # Calculate relative path from pages_dir
                rel_path = os.path.relpath(input_path, pages_dir)
                output_path = os.path.join(output_dir, rel_path)

                url_path = '/' + rel_path.replace('\\', '/')
                urls_for_sitemap.append(url_path)

                with open(input_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Simple extraction for title (can be enhanced)
                title_guess = rel_path.replace('.html', '').replace('-', ' ').title()
                if title_guess == 'Index':
                    title_guess = 'Home'

                # Base Schema
                schema = """{
      "@context": "https://schema.org",
      "@type": "LegalService",
      "name": "A.G. Law Associates",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Lukarganj",
        "addressLocality": "Prayagraj",
        "addressRegion": "UP",
        "addressCountry": "IN"
      },
      "telephone": "+919415348684",
      "url": "https://www.aglawassociates.in"
    }"""

                page_data = {
                    "title": title_guess,
                    "description": f"A.G. Law Associates - {title_guess}.",
                    "content": content,
                    "schema": schema
                }

                generate_html(page_data, output_path, url_path)
                print(f"Generated: {output_path}")

    # Generate SEO files
    generate_sitemap(urls_for_sitemap, os.path.join(output_dir, 'sitemap.xml'))
    print("Generated sitemap.xml")

    generate_robots(os.path.join(output_dir, 'robots.txt'))
    print("Generated robots.txt")

    # Output is now root directory, no need to copy assets

    print("Build complete.")

if __name__ == "__main__":
    main()
