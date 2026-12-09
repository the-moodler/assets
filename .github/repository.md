
# Repository settings

![md] [Back to the readme][readme]

The repository's description, website and topics on GitHub, kept in files here so they aren't lost if they're changed on the web page.

**Contents:** [Files](#files) · [Applying them](#applying-them)

<!-- Link references -->

[readme]: <../readme.md>
[repository-json]: <repository.json>
[topics-json]: <topics.json>
[gh]: <https://cli.github.com/>

---

## Files

| File                                         | Holds                                                    |
|----------------------------------------------|----------------------------------------------------------|
| ![json] [`repository.json`][repository-json] | The description, and the repository's URL as its website |
| ![json] [`topics.json`][topics-json]         | The topics                                               |

---

## Applying them

Edit the files, then run these from the project folder with the ![url] [GitHub CLI][gh]. The topics command replaces every topic with the ones in the file.

```powershell
gh api -X PATCH repos/the-moodler/assets --input .github/repository.json --silent
```

```powershell
gh api -X PUT repos/the-moodler/assets/topics --input .github/topics.json --silent
```

> [!NOTE]
> The Releases, Packages and Deployments boxes on the repository page can't be set this way. They're turned off by hand, with the cog beside **About**.

![md] [Back to the readme][readme]

<!-- Icons: start -->

[json]: https://the-moodler.github.io/assets/v/latest/file-icons/j/json-16.png
[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[url]: https://the-moodler.github.io/assets/v/latest/link-icons/url-16.png

<!-- Icons: end -->
