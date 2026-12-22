# Consensus Algorithm
A mechanism by which data is synchronised across computer and kept in a consistent state. An integral part of a [blockchain](blockchain.md) network.

Many consensus algorithms use tokens rewards as an economic incentive for partipants to maintain servers which [mine](mining.md), [stake](staking.md) or participate in the consensus algorithm.

## Proof of Work

An algorithm where blocks in the blockchain are validated by the consumption of physical resources (energy, compute cycles) to solve hash-function inversion problems to create a global sortition function.

## Proof of Stake

An algorithm where blocks in the blockchain are validated by the staking of on-chain assets to provide a weighted global sortition function where virtual wealth corresponds to probabilistic governance.

## Proof of Authority

An algorithm where blocks in the blockchain are validated by a closed and fixed set of pre-selected authorities which confirm transactions via quorum voting. Often uses mechanisms from classical computer science algorithms such as Paxos and Raft.

## Proof of Space

An algorithm where blocks in the blockchain are validated by the consumption of digital resources such as random access memory or disk space. The global sortition functions weighted based on the size and availability of these digital space resources.

## Open Representative Voting

An algorithm used by Nano (XNO), where there is no single chain of blocks: each account has its own chain, a block is a single transaction signed by the account owner, so a conflict (fork) can only come from an owner signing two blocks for the same position. Every account delegates its balance as voting weight to a representative of its choice, can change that choice at any time, and the delegated funds are neither locked nor staked. Representatives vote on each block, and each node treats a block as final once votes for it reach a quorum of the online voting weight. Representatives earn no block reward or transaction fee, so there is no token reward for maintaining the servers; anti-spam is a small proof of work attached to each block.

## References
1. Rosenthal, David. n.d. ‘Stanford Lecture on Cryptocurrency’. Accessed 2 March 2022. https://blog.dshr.org/2022/02/ee380-talk.html.
1. Plant, Luke. 2022. ‘The Technological Case against Bitcoin and Blockchain’. Luke Plant’s Home Page. 5 March 2022. https://lukeplant.me.uk/blog/posts/the-technological-case-against-bitcoin-and-blockchain/.
1. Weaver, Nicholas. 2018. Blockchains and Cryptocurrencies: Burn It With Fire. Berkeley School of Information. https://www.youtube.com/watch?v=xCHab0dNnj4.
1. Schneier, Bruce. 2019. ‘There’s No Good Reason to Trust Blockchain Technology’. Wired Magazine. https://www.wired.com/story/theres-no-good-reason-to-trust-blockchain-technology/.
1. LeMahieu, Colin. 2018. ‘Nano: A Feeless Distributed Cryptocurrency Network’. https://content.nano.org/whitepaper/Nano_Whitepaper_en.pdf.
1. Nano Foundation. n.d. ‘Protocol Design - ORV Consensus’. Nano Documentation. Accessed 23 December 2026. https://docs.nano.org/protocol-design/orv-consensus/.
