/*
   PolinRider rules, 23/12/2026
   https://github.com/Minhal-sami1/polinrider-live-capture
*/

import "hash"

rule PolinRider_LiveCapture_Artifacts_2026_12_23
{
    meta:
        description = "Exact files captured live from PolinRider's C2 on 2026-12-23 (SHA-256)"
        author      = "Minhal Abdul Sami, Abdul Rehman"
        date        = "2026-12-23"
        reference   = "https://github.com/Minhal-sami1/polinrider-live-capture"
        sha256      = "cls dc45f264c338c024b67c666cea25ffb247e0e4261cf40af6a4ddd2627ccc722f; ls 228f3c5924325161c398a6c2b66334397b850b6d9248fd1a6ccd65ba1b567eda; clb 42335b1f9392ad306eefa6529987ea61c0763c597eaa0ff449092a438d2971c1; inz 3bdf6e07bd7dabaf1d00fe9e7338ca5446dee9d55c802015922e1319e8da946a; npm-migrate c78d2fc2020fb9445958be0c3da53c18c83a40d7d7d186cc974b109d13279598; boot a4a9426cea9670d1acc19f263f874fb486c8650540392a517f2d431f0ce94609; python-wrapper b0ecee6f7a977129dc7da1e41499e4c44aee4dbaaba5a7f808d33dc4e49f8434; python-stage 63bfed0df3e2e4535bf0e0553310453f48473f764a8c85aac4569ae25e33cbd0; chain-0x87ee fa7d97d3e52e4cfd24fb85cbb35f6447c7aa5b40f73f825d312ca9375fd24f67"
    condition:
        hash.sha256(0, filesize) == "dc45f264c338c024b67c666cea25ffb247e0e4261cf40af6a4ddd2627ccc722f" or
        hash.sha256(0, filesize) == "228f3c5924325161c398a6c2b66334397b850b6d9248fd1a6ccd65ba1b567eda" or
        hash.sha256(0, filesize) == "42335b1f9392ad306eefa6529987ea61c0763c597eaa0ff449092a438d2971c1" or
        hash.sha256(0, filesize) == "3bdf6e07bd7dabaf1d00fe9e7338ca5446dee9d55c802015922e1319e8da946a" or
        hash.sha256(0, filesize) == "c78d2fc2020fb9445958be0c3da53c18c83a40d7d7d186cc974b109d13279598" or
        hash.sha256(0, filesize) == "a4a9426cea9670d1acc19f263f874fb486c8650540392a517f2d431f0ce94609" or
        hash.sha256(0, filesize) == "b0ecee6f7a977129dc7da1e41499e4c44aee4dbaaba5a7f808d33dc4e49f8434" or
        hash.sha256(0, filesize) == "63bfed0df3e2e4535bf0e0553310453f48473f764a8c85aac4569ae25e33cbd0" or
        hash.sha256(0, filesize) == "fa7d97d3e52e4cfd24fb85cbb35f6447c7aa5b40f73f825d312ca9375fd24f67"
}

rule PolinRider_Markers_2026_12
{
    meta:
        description = "PolinRider markers, dead-drop wallet key, XOR keys and path strings observed in live stages"
        author      = "Minhal Abdul Sami, Abdul Rehman"
        date        = "2026-12-23"
        reference   = "https://github.com/Minhal-sami1/polinrider-live-capture"
        tlp         = "WHITE"
    strings:
        $hello = "helloipbot!!" ascii wide
        $rs    = "/*RS260605*/" ascii
        $m1    = "/*M260630A*/" ascii
        $shim  = "/*NPM_WS_SHIM*/" ascii
        $k1    = "q4FZkxX{!h,Sr3=@" ascii
        $k2    = "y-p_>d$0B&@^1aQk" ascii
        $k3    = "ThZG+0jfXE6VAGOJ" ascii
        $p1    = ".npm-ws-runner.js" ascii
        $p2    = "verify-human/" ascii
        $p3    = "/0x/npm-migrate" ascii
        $p4    = "/0x/clb" ascii
    condition:
        any of ($hello, $rs, $m1, $shim, $k1, $k2, $k3) or 2 of ($p1, $p2, $p3, $p4)
}

rule PolinRider_VSCode_Task_Persistence
{
    meta:
        description = "VS Code/Cursor folderOpen task running a bundled .vscode/ini through node (PolinRider initial-access pattern)"
        author      = "Minhal Abdul Sami, Abdul Rehman"
        date        = "2026-12-23"
        reference   = "https://github.com/Minhal-sami1/polinrider-live-capture"
    strings:
        $a = "\"runOn\"" ascii
        $b = "folderOpen" ascii
        $c = ".vscode/ini" ascii
        $d = "workspace:run-ini" ascii
        $e = "workspace:on-folder-open" ascii
    condition:
        all of ($a, $b) and any of ($c, $d, $e)
}
