# Installing jstack

Agents: the setup steps live in the `jstack-setup` skill, so they can be run again and stay current.
Follow [skills/general/jstack-setup/SETUP.md](skills/general/jstack-setup/SETUP.md).

People: install the setup skill, then say **"jstack setup"** to your agent:

```sh
npx -y skills add jiveshkalra/jstack -g -y -s jstack-setup -s jstack-update
```

Later, say **"jstack update"** to pick up what changed
([CHANGES.md](skills/general/jstack-setup/CHANGES.md)).
