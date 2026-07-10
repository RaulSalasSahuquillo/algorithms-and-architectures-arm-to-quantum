/* ==============================================================================
 * Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
 * Distributed under the terms of the Raúl Private License v1.1 (RPL-v1.1).
 *
 * This software and associated files are part of an external research project.
 * Inspection, review, and educational use are permitted. Commercial use,
 * independent modifications, or external forks are strictly prohibited without
 * prior discussion and explicit written consent from the Copyright Holder.
 *
 * Contributions must be submitted via Pull Requests to the original repository.
 * For full terms and conditions, see the LICENSE file in the project root.
 * ============================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    const urlInput = document.getElementById('urlInput');
    const generateBtn = document.getElementById('generateBtn');
    const outputSection = document.getElementById('outputSection');
    const resultsContainer = document.getElementById('results');
    const copyBtn = document.getElementById('copyBtn');
    const btnText = generateBtn.querySelector('.btn-text');
    const loader = generateBtn.querySelector('.loader');

    generateBtn.addEventListener('click', async () => {
        const text = urlInput.value.trim();
        if (!text) return;

        // Reset UI
        toggleLoading(true);
        outputSection.classList.add('hidden');
        resultsContainer.textContent = '';

        const urls = text.split('\n').map(line => line.trim()).filter(line => line);
        const citations = [];

        for (const url of urls) {
            try {
                const citation = await createCitation(url);
                citations.push(citation);
            } catch (error) {
                console.error(`Error processant ${url}:`, error);
                citations.push(`- [ ] Error al processar [${url}](${url}): ${error.message}`);
            }
        }

        displayResults(citations);
        toggleLoading(false);
    });

    copyBtn.addEventListener('click', () => {
        const text = resultsContainer.textContent;
        navigator.clipboard.writeText(text).then(() => {
            const originalText = copyBtn.textContent;
            copyBtn.textContent = 'Copiat!';
            setTimeout(() => copyBtn.textContent = originalText, 2000);
        });
    });

    function toggleLoading(isLoading) {
        generateBtn.disabled = isLoading;
        if (isLoading) {
            btnText.style.display = 'none';
            loader.style.display = 'inline-block';
        } else {
            btnText.style.display = 'inline-block';
            loader.style.display = 'none';
        }
    }

    async function createCitation(url) {
        // Use allorigins.win as CORS proxy
        const proxyUrl = `https://api.allorigins.win/get?url=${encodeURIComponent(url)}`;

        try {
            const response = await fetch(proxyUrl);
            const data = await response.json();

            if (!data.contents) throw new Error("No s'ha pogut obtenir el contingut");

            const parser = new DOMParser();
            const doc = parser.parseFromString(data.contents, "text/html");

            const metadata = extractMetadata(doc, url);
            return formatAPA(metadata);

        } catch (error) {
            // Fallback if fetch fails
            console.warn(`Fetch failed for ${url}, returning basic info.`);
            return formatAPA({
                url: url,
                author: 'Desconegut',
                date: 's.d.',
                title: 'Desconegut',
                siteName: 'Desconegut'
            });
        }
    }

    function extractMetadata(doc, url) {
        // Helper to get content from meta tags
        const getMeta = (qs) => {
            const el = doc.querySelector(qs);
            return el ? el.getAttribute('content') || el.textContent : null;
        };

        // 1. Author
        let author = getMeta('meta[name="author"]') ||
            getMeta('meta[property="article:author"]') ||
            getMeta('meta[name="twitter:creator"]');

        // Clean up author (sometimes it's a URL or too long)
        if (author && (author.includes('http') || author.length > 50)) author = null;
        if (!author) author = 'Desconegut';


        // 2. Date
        let dateStr = getMeta('meta[property="article:published_time"]') ||
            getMeta('meta[name="date"]') ||
            getMeta('meta[name="pubdate"]');

        let formattedDate = 's.d.'; // sense data
        if (dateStr) {
            try {
                const dateObj = new Date(dateStr);
                if (!isNaN(dateObj)) {
                    // APA format: (Year, Month Day) or just (Year)
                    const year = dateObj.getFullYear();
                    const month = dateObj.toLocaleString('ca-ES', { month: 'long' });
                    const day = dateObj.getDate();
                    formattedDate = `${year}, ${day} ${month}`; // Catalan format: 2024, 1 gener
                }
            } catch (e) {
                console.warn('Could not parse date:', dateStr);
            }
        }


        // 3. Title
        let title = getMeta('meta[property="og:title"]') ||
            getMeta('meta[name="twitter:title"]') ||
            doc.title;
        if (!title) title = 'Títol desconegut';


        // 4. Site Name
        let siteName = getMeta('meta[property="og:site_name"]') ||
            getMeta('meta[name="application-name"]');

        if (!siteName) {
            // Try to extract domain name as fallback
            try {
                const urlObj = new URL(url);
                siteName = urlObj.hostname.replace('www.', '');
            } catch (e) {
                siteName = 'Lloc web desconegut';
            }
        }

        return { author, date: formattedDate, title, siteName, url };
    }

    function formatAPA(inputs) {
        // APA 7 Webpage: Author, A. A. (Year, Month Day). Title of page. Site Name. URL
        let { author, date, title, siteName, url } = inputs;

        // Ensure proper capitalization for "Desconegut" if used
        if (author === 'Desconegut') author = 'Desconegut';

        // APA usually requires Italic title for standalone works (websites often are)
        // Markdown format: - **Author**. (Date). _Title_. Site Name. URL

        return `- ${author}. (${date}). *${title}*. ${siteName}. ${url}`;
    }

    function displayResults(citationsList) {
        resultsContainer.textContent = citationsList.join('\n\n');
        outputSection.classList.remove('hidden');
    }
});