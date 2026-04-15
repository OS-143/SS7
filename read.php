<?php

$x = new DOMDocument();
$x->load("Movie.xml");

$m = $x->getElementsByTagName("movie");

foreach($m as $v)
{
    $t = $v->getElementsByTagName("title")->item(0)->nodeValue;
    $a = $v->getElementsByTagName("actor")->item(0)->nodeValue;

    echo "Movie: ".$t."<br>";
    echo "Actor: ".$a."<br><br>";
}

?>