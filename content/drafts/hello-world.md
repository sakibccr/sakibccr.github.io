---
title: hello world
slug: hello-world
category: post
---

there's an internet saying that floats around: "whenever a developer publishes their blog, they start with explaining how their own static site generator works." so here's mine:

i wanted something dead simple. before going into the static site generator script itself, couple of ground rules about the design first:

- no images
- no javascript
- system fonts only
- three colors only: background, text, accent
- informal, always loweracase text
- topics are not resume-adjacent

each of these rules has a singular purpose: to let me write.

you see, i have been *avoiding writing*. i have been polishing the design, polishing the script, waiting for a good topic for a long time. and each of these decisions was really preventing me from writing. so, i decided to do this instead: whenever i get confused about a particular thing, i will chose the easiest one, and leave it at that.

i was confused about the colorscheme for long time. i hunted color schemes throughout the internet, for the *best* one that expresses my personality. it turns out, it was a waste of time. so from now, just three default colors.

i was confused about adding images, that means i have to choose which images to include. so i just decided, no images.

once i was confused, if the first character inside quation marks be uppercase, so i decided no uppercase letters. the important thing is to write. it seems, due to these decisions, it was super easy to avoid writing, so i got rid of those.

the last one was an important one. initially, the opposite of it was the goal. but that created a pressure of sort, that really handicapped me. so i decided the opposite from now.

# the script

initially, i wanted cover everything: categories, image compression, drafts handling etc. but for the same reason as above, i decided to make it as simple as possible. so i started with a function that converts a single markdown file to html.

```PYTHON
import markdown


def convert_to_html(str):
    md = markdown.Markdown()
```

in my content directory, i have a `drafts` directory. markdown files inside this are kept in the repo, but never published. once a post is good enough for publication, i change it's category from `draft` to something else, like `blog` or `til`. the script then puts them in the appropriate directories after conversion.

after each file is processed, a list of posts are rendered in the home page.

that's it.
