---
title: hello world
slug: hello-world
category: post
published_at: 2026-12-21
---

there's recurring joke about blogging by developers:

> whenever a developer publishes their blog, they start by explaining how their own static site generator works.

here's how mine came to be, plus how i overcame the most difficult blocker: *the urge to polish the process* instead of actually writing anything.

## background

*thinking* is the most important skill a human can have. i have been convinced for a while that *writing* is a great tool for thinking well. much like everything else, to learn writing, you must keep on writing. therefore, i wanted to write more. that presented a lot of choices i must make. these quickly created a decision paralysis that allowed me *not* to write and keep brainstorming, tinkering and *polishing the process*.

## the paralysis

it started with this easy question: should i just journal with pen and paper or should i use an app? both has pros and cons. using pen and paper has a *real world*, *physical* quality to it, which is very tempting. you can touch what you wrote. on the other hand, that means you must carry your paper wherever you go. paper is insecure, much more exposed than an app. anyone who sees your notebook can potentially read it. an app on the other hand is very secure behind the safely of your biometrics. but you can't touch what you wrote. in the end, i decided to go digital so i don't have to carry my notebook. the less the friction, the better.

```mermaid
flowchart LR
    A["writing"] --> B["personal blog"]
    B --> C["static site"]
    C --> D["custom generator"]

    A -.-> A1["pen and paper"]
    B -.-> B1["managed hosting"]
    C -.-> C1["hugo / jekyll / gatsby"]

    classDef chosen fill:#dcefe2,stroke:#57956b,color:#204b30,stroke-width:1.5px
    classDef alternative fill:#f1f2f4,stroke:#b8bec7,color:#596273

    class A,B,C,D chosen
    class A1,B1,C1 alternative

    linkStyle 0,1,2 stroke:#57956b,stroke-width:2px
    linkStyle 3,4,5 stroke:#b8bec7,stroke-dasharray:4 3

```

then came the question of publishing? if i use an app, it's so easy to publish. just copy from the app and paste somewhere. i don't use social media sites anymore. so it was easy to decide to create a personal website, a blog for my notes. but which platform should i use? i ruled out managed platforms quickly, i do not know why. on the surface, those seem like a great way to get started. but i guess i really wanted to tinker. so i chose static site generators.

there are same number of static site generators as the number of free floating planets in the milkyway galaxy. i kept tinkering with many of those. wrote a hugo theme for myself, which a few other people started using. for a while, hugo seemed like it. but for some reason, i found their documentation very hard to follow, and updates kept breaking my setup. so i thought, since i know python, i should use one that is made with python. so i kept tinkering with pelican and the like. after some time, i thought, rust based ones are the real deal, mainly because of their speed and shininess. so i explored a few of those. i then for some reason fell back to javascript based ones. all while this was going on, i did not write a single word for publishing.

many many days later, i wrote my own python script, inspired by sunaina pai's awesome [makesite](https://github.com/sunainapai/makesite). with that, i was not happy either. i kept tinkering. wrote a class based one, then wrote a simpler one. added support for tags, then removed them for simplicity. each time i sit to write, i end up creating a new theme. i enjoy the process, but my main goal, to write more, is never achieved.

then came the matter of choosing a font, and a colorscheme. the font should match the semi-casual nature of the site, and the colorscheme should match my personality, i thought. after spending countelss hours, and learning nothing, and not writing a single word, i was tired of it all. i decided to use the system font stack.

## remedies

you see, it's very easy to fall in this loop. tinkering feels like progress. exploring is fun. that is why it's very difficult to escape this. one evening when i was making sure the padding of the `<article>` element is just right, i had an idea. this trap of choices can be broken by one simple idea: chose whatever the easiest in all cases. don't think about what people's opinion. just chose the easiest path, the easiest option and thereby, remove the choices. with this theory, here are a few ground rules that i set for myself in this site:



finally, here's a few things that helped me overcome this.

| choices | decision |
| --- | --- |
| how to show images: grid or carousel | no images |
| fancy animations? | no javascript |
| monospace or google fonts? | system fonts stack |
| color scheme? | three colors only: bg, fg and accent |
| should the first letter inside a quote be uppercase? | everything is lowercased |
| which git plugin to use in obsidianj? | no obsidian, only plain text editor |
| which topic should i write about? | topics should not be resume-adjacent, write whatever |
| my english isn't that good, should i use llms for grammar and stuff? | there should always be some spelling mistakes and grammatical errors in each post |

*no resume-adjacent post* is an important one. desire to write something sharp just like great software people i find in hackernews prevented me writing anything at all. so i decided to the opposite direction.

most importantly, by making these rules, writing feels playful. it makes me want to write.

## the script

now i do not want to break the tradition of explaining how my static site generator script works. i start with a simple python class that represent a single post.

```PYTHON
@dataclass(frozen=True)
class Page:
    slug: str
    title: str
    body: str = ""
    source: Path = Path()
    category: str = "page"
    published_at: datetime | None = None
    template: str = "page.html"
    metadata: dict[str, object] = field(default_factory=dict, repr=False)

    @classmethod
    def from_file(cls, source: Path, category: str) -> "Page":
        """read the file, populate the fields and return an instance of this class"""
        ...

        return cls(
            slug=slug,
            title=title,
            body=post.content,
            source=source,
            category=category,
            published_at=published_at,
            metadata=meta,
        )

    @property
    def destination(self) -> Path:
        """returns where the rendered html will be saved in filesytem"""
        ...

    @property
    def url(self) -> str:
        """returns the url of this post"""
        ...
```

this class is really the heart of this script. once we get a list of page instances, the rest is really simple. checkout the [github repo](https://github.com/sakibccr/sakibccr.github.io) if interested.

i am really happy with my static site generator that is less than 200 loc. i do not have a name for it yet. and i do not plan to give it one, because that feels like yet another trap.

## conclusion

human mind always tries to follow the path of least resistence. in this particular case, i made writing a lower resistence thing than tinkering. on hindsight, it seems very obvious thing to do. maybe, this experience can be used in other aspects of life.
