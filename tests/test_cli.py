from biometricphoto.cli import build_parser


def test_build_parser_accepts_image_argument():
    parser = build_parser()
    args = parser.parse_args(["example.jpg"])
    assert args.image == "example.jpg"
