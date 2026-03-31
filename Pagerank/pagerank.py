import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    ans = dict()
    for key in corpus.keys():
        ans.update({key: 0})

    random_probability = (1 - damping_factor) / len(corpus)

    if len(corpus[page]) == 0:
        for key in corpus.keys():
            ans[key] += 1/len(corpus)
        
        return ans

    for _page in ans:
        ans[_page] += random_probability

        if _page in corpus[page]:
            ans[_page] += damping_factor / len(corpus[page])

    return ans


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    ans = dict()
    for page in corpus:
        ans.update({page: 0})
    
    page = random.choice(list(ans))
    ans[page] += 1

    for i in range(0, n-1):
        model = transition_model(corpus, page, damping_factor)
        tmp = random.random()
        total = 0

        for key, val in model.items():
            total += val

            if tmp <= total:
                page = key
                break
        
        ans[page] += 1
    
    new_ans = dict()
    for key, val in ans.items():
        new_ans.update({key: val/n})
    
    return new_ans


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    initial_rank = 1/len(corpus)
    random_choice_prob = (1-damping_factor)/ len(corpus)

    page_ranks = {page: 1/len(corpus) for page in corpus.keys()}
    new_ranks = {page: None for page in corpus.keys()}
    max_rank_change = initial_rank

    while max_rank_change > 0.001:
        max_rank_change = 0

        for page in corpus:
            surf_prob_choice = 0

            for new_page in corpus:
                if len(corpus[new_page]) == 0:
                    surf_prob_choice += page_ranks[new_page] * initial_rank
                elif page in corpus[new_page]:
                    surf_prob_choice += page_ranks[new_page] / len(corpus[new_page])
            
            new_rank = random_choice_prob + (damping_factor * surf_prob_choice)
            new_ranks[page] = new_rank
        
        norm_factor = sum(new_ranks.values())
        new_ranks = {_page: (rank / norm_factor) for _page, rank in new_ranks.items()}

        for page in corpus:
            rank_change = abs(page_ranks[page] - new_ranks[page])

            if rank_change > max_rank_change:
                max_rank_change = rank_change
        
        page_ranks = new_ranks.copy()
    
    return page_ranks



if __name__ == "__main__":
    main()