.PHONY: check
core.so: core.blood package.blood
	blood build repodna --emit cdylib -o core.so

check: core.so
	blood check
	blood test
	python3 test_cli.py
