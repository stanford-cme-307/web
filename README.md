# Instructions for building and serving website 

## install website on OSX

[say, using instructions here](https://jekyllrb.com/docs/installation/macos/)

- Install ruby with homebrew and chruby
    ```
    brew install chruby ruby-install xz
    ruby-install ruby 3.2.1
    echo "source $(brew --prefix)/opt/chruby/share/chruby/chruby.sh" >> ~/.zshrc
    echo "source $(brew --prefix)/opt/chruby/share/chruby/auto.sh" >> ~/.zshrc
    echo "chruby ruby-3.2.1" >> ~/.zshrc # run 'chruby' to see actual version
    source ~/.zshrc
    ruby -v
    ```
    check that you have the right version, 3.2.1
- Install jekyll: `gem install jekyll`
- Install Bundler: `gem install bundler`
- Install gems: `bundle install`
- Add webrick, since it's not inclueded by default for versions of ruby higher than 3.0: `bundle add webrick`

## build and serve the website

```
bundle exec jekyll serve
```

## deploy the website

GitHub Pages uses the Publish course website workflow. Pull requests run
the handout check. A push to `main` also builds and deploys the site
after the check succeeds. Keep the Pages source set to GitHub Actions.

Build slide PDFs from the sibling `materials` checkout. For example,

```sh
make -C ../materials/lectures update TERM=2026fall PDFS='lp.pdf'
python3 .github/check_handouts.py
```

Commit the PDFs with `.github/materials-source-commits.json`. The check
requires an embedded Beamer handout marker and matching checksum for every
slide PDF added or changed since the last unverified release, plus all slide
links on the current materials page. Untouched historical files stay archived.
Stage new PDFs before running the local check.

# Website template

Just the Class is a GitHub Pages template developed for the purpose of quickly deploying course websites. In addition to serving plain web pages and files, it provides a boilerplate for:

- [announcements](announcements.md),
- a [course calendar](calendar.md),
- a [staff](staff.md) page,
- and a weekly [schedule](schedule.md).

Just the Class is a template that extends the popular [Just the Docs](https://github.com/just-the-docs/just-the-docs) theme, which provides a robust and thoroughly-tested foundation for your website. Just the Docs include features such as:

- automatic [navigation structure](https://just-the-docs.github.io/just-the-docs/docs/navigation-structure/),
- instant, full-text [search](https://just-the-docs.github.io/just-the-docs/docs/search/) and page indexing,
- and a set of [UI components](https://just-the-docs.github.io/just-the-docs/docs/ui-components) and authoring [utilities](https://just-the-docs.github.io/just-the-docs/docs/utilities).

## Getting Started

Getting started with Just the Class is simple.

1. Create a [new repository based on Just the Class](https://github.com/kevinlin1/just-the-class/generate).
1. Update `_config.yml` and `README.md` with your course information. [Be sure to update the url and baseurl](https://mademistakes.com/mastering-jekyll/site-url-baseurl/).
1. Configure a [publishing source for GitHub Pages](https://help.github.com/en/articles/configuring-a-publishing-source-for-github-pages). Your course website is now live!
1. Edit and create `.md` [Markdown files](https://guides.github.com/features/mastering-markdown/) to add more content pages.

Just the Class has been used by instructors at Stanford University ([CS 161](https://stanford-cs161.github.io/winter2021/)), UC Berkeley ([Data 100](https://ds100.org/fa21/)), UC Santa Barbara ([CSW8](https://ucsb-csw8.github.io/s22/)), Northeastern University ([CS4530/5500](https://neu-se.github.io/CS4530-CS5500-Spring-2021/)), and Carnegie Mellon University ([17-450/17-950](https://cmu-crafting-software.github.io/)). Share your course website and find more examples in the [show and tell discussion](https://github.com/kevinlin1/just-the-class/discussions/categories/show-and-tell)!

### Local development environment

Just the Class requires no special Jekyll plugins and can run on GitHub Pages' standard Jekyll compiler. To setup a local development environment, clone your template repository and follow the GitHub Docs on [Testing your GitHub Pages site locally with Jekyll](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/testing-your-github-pages-site-locally-with-jekyll).
