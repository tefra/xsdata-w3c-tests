from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from enum import StrEnum

from xsdata.models.datatype import XmlDate

from output.models.common.xsts_xsd.xlink import TypeType
from output.models.common.xsts_xsd.xml import LangValue

__NAMESPACE__ = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class Appinfo:
    class Meta:
        name = "appinfo"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    source: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


class ExpectedOutcome(StrEnum):
    """
    Enumerates the possible values for the prescribed outcome of a test.

    Values include both (a) the possible values of type ts:test-outcome and
    the following additional values:

    implementation-defined: (For instance tests) The value of the
    [validity] property on the validation root depends upon some property
    or behavior which is explicitly described in the relevant version of
    the spec as "implementation-defined", or for which the spec explicitly
    imposes a requirement that implementations specify their behavior. (It
    follows that this value should never occur for 1.0 tests.)

    (For schema tests) The conformance of the schema depends upon some
    property or behavior explicitly described in the spec as
    "implementation-defined", or for which the spec explicitly imposes a
    requirement that implementations specify their behavior.

    Note: in most cases of implementation-defined behaviors, as a matter of
    test suite design it is better to analyse the set of possible
    implementation behaviors, define version tokens for the possible
    behaviors, and specify more informative results based on those tokens.
    The value implementation-defined is provided for situations where this
    is not feasible for whatever reason.

    implementation-dependent: (For instance tests) The value of the
    [validity] property on the validation root depends upon some property
    or behavior which is explicitly described in the relevant version of
    the spec as "implementation-dependent", or otherwise explicitly
    described as varying among implementations but not
    "implementation-defined". (For XSD 1.0, this will often take the form
    of a normative "may" in the text.)

    (For schema tests) The conformance of the schema depends upon some
    property or behavior explicitly described in the spec as
    "implementation-dependent" or as varying among implementations, but not
    described as "implementation-defined".

    indeterminate: The intended result is indeterminate for one of the
    following reasons, or for other reasons:

    - The result is under-determined (the spec is vague or underspecified),
      but not described explicitly as varying among conforming
      implementations.
    - The spec imposed contradictory requirements on the result. (I.e. the
      result is over-determined.)
    - There is an unresolved dispute within the working group as to what
      the spec requires the result to be. (This includes cases where the
      working group cannot agree on whether the spec explicitly labels the
      result as implementation-dependent or implementation-defined or not,
      as well as cases where the group cannot agree on how to apply the
      spec to the case in hand.)

    N.B. the values implementation-dependent and implementation-defined
    should be used only when the spec is explicit about the
    implementation-dependence of the result and it is thus clear that the
    implementation-dependence is a design choice consciously made by the
    working group. They must not be used in cases where the spec simply
    appeals to some concept which it turns out not to define: such cases
    are to be marked indeterminate.

    Note: in most cases, as a matter of language design it is better for
    the language specification to prescribe clearly a particular result for
    a test, or to identify the result explicitly as implementation-defined
    or implementation-dependent. The value indeterminate is provided for
    situations where this has not been done for whatever reason.

    The value invalid-latent described in earlier drafts of this schema
    document is no longer needed; the version keywords for complex-type
    restriction behaviors can be used to describe the relevant cases more
    precisely.
    """

    VALID = "valid"
    INVALID = "invalid"
    NOT_KNOWN = "notKnown"
    RUNTIME_SCHEMA_ERROR = "runtime-schema-error"
    IMPLEMENTATION_DEFINED = "implementation-defined"
    IMPLEMENTATION_DEPENDENT = "implementation-dependent"
    INDETERMINATE = "indeterminate"
    INVALID_LATENT = "invalid-latent"


class KnownToken(StrEnum):
    """
    Tokens to denote well-known (i.e. documented) versions, features, or
    implementation-defined behaviors, of XSD.

    The known-token type is a union of several other types, each with an
    enumeration of values. Each sub-type defines keywords for a set of
    mutually exclusive versions, features, or behaviors, such that in any
    given schema validation episode, at most one keyword in any subtype
    will apply. For examples, see the various subtypes defined immediately
    below.
    """

    VALUE_1_0 = "1.0"
    VALUE_1_1 = "1.1"
    VALUE_1_0_1E = "1.0-1e"
    VALUE_1_0_2E = "1.0-2e"
    XML_1_0 = "XML-1.0"
    XML_1_0_1E_4E = "XML-1.0-1e-4e"
    XML_1_0_5E = "XML-1.0-5e"
    XML_1_1 = "XML-1.1"
    UNICODE_4_0_0 = "Unicode_4.0.0"
    UNICODE_6_0_0 = "Unicode_6.0.0"
    CTR_ALL_COMPILE = "CTR-all-compile"
    CTR_ALL_RUNTIME = "CTR-all-runtime"
    CTR_ALL_IDEP = "CTR-all-idep"
    RESTRICTED_XPATH_IN_CTA = "restricted-xpath-in-CTA"
    FULL_XPATH_IN_CTA = "full-xpath-in-CTA"
    COMMENTS_AND_PIS_EXCLUDED = "comments-and-PIs-excluded"
    COMMENTS_AND_PIS_INCLUDED = "comments-and-PIs-included"


class SchemaDocumentRefRole(StrEnum):
    PRINCIPAL = "principal"
    IMPORTED = "imported"
    INCLUDED = "included"
    REDEFINED = "redefined"
    OVERRIDDEN = "overridden"


class Status(StrEnum):
    SUBMITTED = "submitted"
    ACCEPTED = "accepted"
    STABLE = "stable"
    QUERIED = "queried"
    DISPUTED_TEST = "disputed-test"
    DISPUTED_SPEC = "disputed-spec"


class TestOutcome(StrEnum):
    """
    Enumerates the possible outcomes of running a test.

    Usually, these are values of the [validity] property on the validation
    root.

    The most common values are:

    valid: (For instance tests) The value of the [validity] property on the
    validation root is valid.

    (For schema tests) The schema is a conforming schema.

    invalid: (For instance tests) The value of the [validity] property on
    the validation root is invalid.

    (For schema tests) The schema is not a conforming schema.

    notKnown: (For instance tests) The value of the [validity] property on
    the validation root is notKnown.

    (For schema tests, this value is meaningless.)

    Note: processors built as instance validators
    (http://www.w3.org/TR/xmlschema11-1/#key-validator) are not required by
    XSD to distinguish between invalid documents and documents with unknown
    validity; it is thus not an absolute requirement (although it is
    desirable for clarity) that a test result distinguish invalid from
    notKnown outcomes.

    One further value is needed only in fairly specialized circumstances
    (but is essential there):

    runtime-schema-error: (For instance tests) The instance has a schema
    with a latent error (see description below in the documentation for
    type ts:expected-outcome); the processor did not detect the latent
    error on the corresponding schema test, but the instance document has
    exposed the error (by including content which is valid against the
    apparent content model of the governing type, but not valid against the
    base type) and the processor has detected the schema error in the
    course of instance validation.

    Note: processors are encouraged, though not required, to distinguish
    this outcome from invalid, since on an instance test invalid normally
    means that the processor has found an invalid instance, not a
    non-conforming schema.

    (For schema tests) The value runtime-schema-error is meaningless for
    schema tests and should not be used for them. (It would be a
    contradiction in terms.).
    """

    VALID = "valid"
    INVALID = "invalid"
    NOT_KNOWN = "notKnown"
    RUNTIME_SCHEMA_ERROR = "runtime-schema-error"


class TestSuiteResultsPublicationPermission(StrEnum):
    W3_C_MEMBERS = "W3C members"
    PUBLIC = "public"


@dataclass(kw_only=True)
class Documentation:
    class Meta:
        name = "documentation"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    source: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class Expected:
    """
    The validation outcome prescribed by the spec for a test in the XSTS.

    This element has one optional attribute:

    - version - a list of version tokens. The result specified is
      applicable to processor configurations supporting all of the
      indicated versions or features of XSD. See the definition of the
      version-info type. It is an error for more than one expected element
      to be applicable to any given processor configuration; this is most
      easily avoided by making sure that any two sibling expected elements
      have version attributes containing mutually exclusive tokens.

    Note: The meaning of the version attribute on this element differs from
    its meaning elsewhere.

    On tests and elements for groups of tests (testGroup etc.), a version
    attribute of the form version="x y z" means "If any of x, y, or z are
    supported, tests in this group are applicable."

    On the expected element, the meaning changes in a crucial way: the
    tokens are connected with an implicit and, not an or. So version="x y
    z" means "If all of x, y, or z are supported, the prescribed outcome is
    as described. So on a test group, version="1.0 1.1" means tests for
    both versions are included. On an expected element, version="1.0 1.1"
    would mean the expected result holds only if a given processor is using
    both version 1.0 and version 1.1 in the same validation episode. Since
    the two tokens are defined as mutually exclusive, this would be a
    contradiction.

    As a matter of test suite design, it is a good idea to keep version
    attributes on expected elements to a single token if possible, to
    minimize opportunities for confusion.

    And one required attribute:

    - validity - indicates the expected outcome of the test, using a value
      of type ts:expected-outcome. For an instance test, this typically
      indicates the expected value of the [validity] property on the root
      element of the instance document, or indicates that the value may
      vary among processors. For a schema test, this indicates whether the
      schema created from the schema documents in the test is expected to
      be a conforming schema (valid) or a non-conforming schema (invalid).
      The value notKnown has no meaning for a schema test.
    """

    class Meta:
        name = "expected"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    validity: ExpectedOutcome = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Annotation:
    """
    This is an exact copy of the annotation element defined in the Schema
    Recommendation.

    It is duplicated here in order to replicate the functionality of the
    xsd:annotation element and because the Schema for Schemas cannot be
    imported.
    """

    class Meta:
        name = "annotation"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    appinfo_or_documentation: list[Appinfo | Documentation] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "appinfo",
                    "type": Appinfo,
                },
                {
                    "name": "documentation",
                    "type": Documentation,
                },
            ),
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Ref:
    class Meta:
        name = "ref"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/XML/2004/xml-schema-test-suite/",
        },
    )
    type_value: TypeType = field(
        default=TypeType.LOCATOR,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class StatusEntry:
    class Meta:
        name = "statusEntry"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/XML/2004/xml-schema-test-suite/",
        },
    )
    status: Status = field(
        metadata={
            "type": "Attribute",
        }
    )
    date: XmlDate = field(
        metadata={
            "type": "Attribute",
        }
    )
    bugzilla: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:https?://.*)$",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class TestResult:
    """
    The result of an individual instance test or a schema test.

    This element has four required attributes:

    - validity - the validition outcome of the test. A value of type
      ts:expected-outcome, i.e. one of "valid", "invalid", "notKnown", or
      "runtime-schema-error".
    - set - the value of the "name" attribute of the test set to which the
      test belongs.
    - group - the value of the "name" attribute of the test group to which
      the test belongs.
    - test - the value of the "name" attribute of the schema test or
      instance test, the validation outcome of which this result reports.

    NOTE: The "set", "group" and "test" attributes are used to uniquely
    identify the test within the XSTS for which this result reports the
    validation outcome. Each matches the "name" attribute of the respective
    element in the test suite.

    This element has one optional attribute:

    - normalizedLoad - a relative load value, intended as an indicator of
      the resource requirements of an individual test. Values may be based
      on processing time, memory usage or a combination of the two. Values
      should be in the vicinity of 1.0.

    The element has one optional element:

    - annotation - zero or more instances of more detailed
      (ts:documentation) or structured (ts:appinfo) information or
      commentary regarding the individual test result. Reporters are
      encouraged to use annotation/appinfo to report more detailed outcome
      information, such as error and warning messages.
    """

    class Meta:
        name = "testResult"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    validity: TestOutcome = field(
        metadata={
            "type": "Attribute",
        }
    )
    set: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    group: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    test: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    normalized_load: Decimal | None = field(
        default=None,
        metadata={
            "name": "normalizedLoad",
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class Current(StatusEntry):
    """
    The current status of a test in the XSTS.

    This element has two attributes, both of which are required:

    - status - the status of the test. One of "accepted", "stable",
      "disputed-test" or "disputed-spec" (see the XSTS website for an
      explanation of these values).
    - date - the date on which the test or the metadata (including the
      value in the status attribute, but also anything else of importance)
      was last changed.
    """

    class Meta:
        name = "current"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class DocumentationReference(Ref):
    """
    A link to documentation relevant to a test, such as a link to the
    Recommendation, an erratum, an archived email discussion, etc.
    """

    class Meta:
        name = "documentationReference"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class InstanceDocument(Ref):
    class Meta:
        name = "instanceDocument"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class Prior(StatusEntry):
    """
    A former status of a test in the XSTS.

    This element has two attributes, both of which are required:

    - status - the former status of the test. One of "accepted", "stable",
      "disputed-test" or "disputed-spec" (see the XSTS website for an
      explanation of these values).
    - date - the date on which the test or the metadata (including the
      value in the status attribute, but also anything else of importance)
      was last changed.
    """

    class Meta:
        name = "prior"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class SchemaDocumentRef(Ref):
    """
    :ivar role: Describes how the schema document is used. A "principal"
        schema document is not referenced from any other; the other
        roles indicate that a schema document is referenced from others
        using xs:import, xs:include, xs:redefines, or xs:override.

        This attribute is a late introduction and is not widely used.
    """

    class Meta:
        name = "schemaDocumentRef"

    role: SchemaDocumentRefRole | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class TestSetRef(Ref):
    class Meta:
        name = "testSetRef"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class TestSuiteResults:
    """
    This is the root element of a document containing a test result report.

    The report takes the form of a set of test results returned by a
    processor/validator when run against the XSTS.

    It has three required attributes:

    - suite - the name of the test suite to which these results correspond.
      This should be the value of the name attribute of the testSuite
      element at the root of the test suite document describing the tests
      to which these results correspond.
    - processor - some identifying information for the processor/ validator
      which produced the reported results. The value of this attribute is
      left to the discretion of the reporter.
    - submitDate - the date on which these results were submitted to the
      XSTS Task Force.

    The element also has one optional attribute:

    - publicationPermission - the degree to which the result reporter
      authorizes the W3C to disseminate the reported results. One of "W3C
      members" or "public" (see the XSTS website for an explanation of
      these values). If this attribute is absent, no permission to publish
      is granted.

    This element has two optional elements:

    - annotation - zero or more instances of more detailed
      (ts:documentation) or structured (ts:appinfo) information or
      commentary regarding the enclosed test results.
    - testResult - any number of reports of the results of individual
      tests. Any results may be omitted, particularly those for tests of
      features for which the processor claims no support.
    """

    class Meta:
        name = "testSuiteResults"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    test_result: list[TestResult] = field(
        default_factory=list,
        metadata={
            "name": "testResult",
            "type": "Element",
        },
    )
    suite: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    processor: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    submit_date: XmlDate = field(
        metadata={
            "name": "submitDate",
            "type": "Attribute",
        }
    )
    publication_permission: TestSuiteResultsPublicationPermission | None = (
        field(
            default=None,
            metadata={
                "name": "publicationPermission",
                "type": "Attribute",
            },
        )
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class InstanceTest:
    """
    This element groups together information about an instance document
    which should be validated against the schema referenced in the
    enclosing testGroup.

    Note: per section 5.2 "Assessing Schema-Validity" of the Recommendation
    "XML Schema Part 1: Structures", validation may be started in a variety
    of ways. For the purposes of the XSTS, only the third method shall be
    used:

    The processor starts from Schema-Validity Assessment (Element) (3.3.4)
    with no stipulated declaration or definition.

    The validation root is the outermost element in the instance document.

    The instanceTest element has one required attribute:

    - name - the name of the instance document, which must differ from the
      name of any other schemaTest or instanceTest element within the
      enclosing testGroup

    and one attribute which is optional, for signaling that the test is
    applicable only to a particular set of versions of XSD:

    - version - Tests which only apply to certain versions of XML Schema
      list those versions in the version attribute. Processors supporting
      any version or feature indicated by a keyword in the attribute should
      run the test. (Or, more declaratively: the test is meaningful to any
      processor which supports any of the features or versions listed.) If
      no value is specified, all processors which haven't already skipped
      the enclosing test group, test set, or test suite should run the
      test. The value is a list of version tokens. See the definition of
      the version-info type. Note: running instance tests with a processor
      for an inapplicable version may produce an failure owing to
      non-conformant constructs in the schema document; if the processor
      does not detect the problem or continues anyway, the results are
      certain to be meaningless.

    One child element is required:

    - instanceDocument - a link to a file containing the instance document.

    Four child elements may optionally be present:

    - annotation - zero or more instances of general documentation
    - expected - the prescribed validation outcome for the instance
      document. Optional, and repeatable. Each expected element indicates
      the result on this test for a particular set of versions of the
      language.
    - current - the current status of this test in the XSTS (an indication
      of the test's accuracy in testing the feature it is intended to
      test).
    - prior - the history of any changes in the status of this test.

    The elements "expected" and "current" may be absent when tests are
    contributed, but will always be present for tests included in the XSTS.

    The current and prior elements should be used to keep a change history
    of the test; see discussion under the schemaTest element.
    """

    class Meta:
        name = "instanceTest"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    instance_document: InstanceDocument = field(
        metadata={
            "name": "instanceDocument",
            "type": "Element",
        }
    )
    expected: list[Expected] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    current: Current | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prior: list[Prior] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class SchemaDocument(SchemaDocumentRef):
    class Meta:
        name = "schemaDocument"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"


@dataclass(kw_only=True)
class TestSuite:
    """
    The root element of a document describing a set of tests for one or
    more versions of W3C XML Schema.

    The element has three attributes, each of which is required:

    - name - the name of this test suite.
    - releaseDate - the date on which this test suite was released. This
      value serves to identify the version of the test suite.
    - schemaVersion - the versions of XSD for which the tests are designed.
      This has documentary function only, and is intended for human
      readers. The machine-processable version information is handled by
      the version attribute.
    - version - a list of version tokens indicating versions and features
      for which at least some tests in the test suite are applicable. Any
      processor or processor configuration which supports any of the tokens
      given should run the tests. Processors which support none of the
      named features can skip the entire test suite without loss. If no
      version value is given, or if the value is the empty string, all
      processors should run the tests. For example version="1.1" on a test
      suite element indicates that XSD 1.1 processors will find relevant
      tests, and XSD 1.0 processors will not, while version="1.0 1.1", or
      no version attribute at all, indicates that the test suite contains
      tests relevant to both. Logically, the version attribute on the
      testSuite element, if given explicitly, should include all the tokens
      used on any testSet, testGroup, schemaTest, or instanceTest in the
      test suite, and no others. This is not necessarily enforced, however,
      by the schema for this vocabulary.

    Two child elements may optionally be present:

    - annotation - zero or more instances of general documentation.
    - testSetRef - a set of references to the sets of tests which make up
      this test suite. No two test sets referenced may have the same name.
    """

    class Meta:
        name = "testSuite"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    test_set_ref: list[TestSetRef] = field(
        default_factory=list,
        metadata={
            "name": "testSetRef",
            "type": "Element",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    release_date: XmlDate = field(
        metadata={
            "name": "releaseDate",
            "type": "Attribute",
        }
    )
    schema_version: str = field(
        metadata={
            "name": "schemaVersion",
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class SchemaTest:
    """
    This element groups together information about the schema for a
    particular test group.

    It has one attribute which is required:

    - name - the name of the schema test, which must be unique within the
      enclosing testGroup (i.e. it must differ from the name(s) of any
      associated instanceTest elements).

    and one attribute which is optional, for identifying a subset of
    versions and/or editions for which the test is valid:

    - version - Tests which only apply to certain versions of XML Schema
      list those versions in the version attribute. Processors supporting
      any version or feature indicated by a keyword in the attribute should
      run the test. (Or, phrased more declaratively: the test is meaningful
      to any processor which supports any of the features or versions
      listed.) If no value is specified, all processors which haven't
      already skipped the enclosing test group, test set, or test suite
      should run the test. The value is a list of version tokens. See the
      definition of the version-info type. Note that the omission of a
      version token on a schema test is in some sense strictly advisory:
      any schema test is meaningful for any processor in any configuration.
      For processor configurations not supporting any of the features or
      versions named, the expected result is that the schema is not a
      conforming schema. This will not be indicated with an explicit
      expected element.

    One child element is required:

    - schemaDocument - at least one link to a file containing a schema
      document. The schema for the test is constructed from the set (or
      from other schemas via import).

    Four child elements may optionally be present:

    - annotation - zero or more instances of general documentation
    - expected - indicates the conformance or non-conformance of the schema
      described by the schema document(s) (valid = conformant, invalid =
      non-conformant).
    - current - the current status of this test in the XSTS (an indication
      of the test's accuracy in testing the feature it is intended to
      test).
    - prior - the history of any changes in the status of this test.

    The elements "expected" and "current" may be absent when tests are
    contributed, but will always be present for tests included in the XSTS.

    The current and prior elements were originally designed for tracking
    changes of status in tests; they can and should be used to keep a
    general change history of the test. Whenever anything changes that may
    be of importance for users of the test suite, it is appropriate to
    clone the existing current element into a pair of similar elements,
    then rename the second one prior. In the new current element, the
    change made should be described in the annotation children, and the
    date of the change should be recorded.

    Examples: The status of the test changes. The expected result is
    questions and reaffirmed. The expected result is changed, or multiple
    expected results are given for different processor configurations.

    For status changes involving bug reports, the relevant status entries
    should have a Bugzilla cross-reference.
    """

    class Meta:
        name = "schemaTest"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    schema_document: list[SchemaDocument] = field(
        default_factory=list,
        metadata={
            "name": "schemaDocument",
            "type": "Element",
            "min_occurs": 1,
        },
    )
    expected: list[Expected] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    current: Current | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    prior: list[Prior] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class TestGroup:
    """
    This element groups a collection of closely related tests.

    All instance tests in the group are to be validated against the same
    schema; if a schemaTest is present, it is the schema produced for that
    test which should be used for the instance tests; if no schemaTest is
    present, the instance tests should be validated against a schema
    consisting only of the built-in components.

    The testGroup element has one attribute which is required:

    - name - an identifier for the testGroup which differs from the name of
      any other testGroup in the enclosing testSet.

    And one attribute which is optional:

    - version - a list of version tokens, indicating that the tests in the
      group are applicable to implementations supporting any of the
      versions or features or behaviors indicated. Any processor or
      processor configuration which supports any of the features indicated
      should run the tests. Processors which support none of them can skip
      the entire test set. See the definition of the version-info type.
      Logically, all keywords appearing here should also appear in the
      version attribute of the enclosing testSet, if it has one.

    Four child elements may optionally be present:

    - annotation - zero or more instances of general documentation.
    - documentationReference - any number of references to external
      documentation upon which the test is based, e.g. links to relevant
      sections of the Recommendation, to the Errata, etc.
    - schemaTest - at most on schemaTest element, containing any number of
      schemaDocument elements, each of which holds information on a single
      schema document. When more than one schema document is present, a
      single schema is constructed from the set (or from other schemas via
      import). Note: XSD's rules for schema composition mean that the order
      in which schema documents are encountered may be significant. When
      more than one schema document is listed in the schemaTest element,
      the test should be run as if the schema documents given were loaded
      one by one, in order. For most processors that will correspond to the
      result of processing an otherwise empty schema document for an
      otherwise unused namespace, containing one xsd:import element for
      each schema document listed in the schemaTest, with the location
      indicated, in a processing mode that involves following the
      schema-location hints in import statements. Note: the working group
      has made no decision on whether the schema should be constructed
      solely from the schema documents listed in the schemaTest element, or
      from those schema documents plus the transitive closure of their
      references to other schema documents. Similarly, the working group
      has not decided whether schemaLocation hints in the instance tests
      should be honored or not. It is therefore advisable to draft test
      cases without dependencies on schemaLocation hints and the like.
      Note: work is pending on these issues of schema composition. When
      it's complete, this part o the test suite schema may be expected to
      change. Schema documents may be omitted, for the purpose of testing a
      processor's validation of an instance containing only the built-in
      datatypes defined in the Recommendation.
    - instanceTest - any number of elements, each of which holds
      information on a single instance document to be validated against the
      included schema.
    """

    class Meta:
        name = "testGroup"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    documentation_reference: list[DocumentationReference] = field(
        default_factory=list,
        metadata={
            "name": "documentationReference",
            "type": "Element",
        },
    )
    schema_test: SchemaTest | None = field(
        default=None,
        metadata={
            "name": "schemaTest",
            "type": "Element",
        },
    )
    instance_test: list[InstanceTest] = field(
        default_factory=list,
        metadata={
            "name": "instanceTest",
            "type": "Element",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class TestSet:
    """
    The root element of a document describing a set of tests, normally from
    a single contributor.

    A contributor may supply any number of testSet files.

    Note: In order to make it possible to browse the test suite in a
    browser, it is helpful if large test collections are broken up into
    several testSet documents of no more than a megabyte or so each. If
    contributions have larger testSet documents, they may be broken up into
    smaller ones.

    The element has two attributes:

    - contributor (required) - the name of the contributor of this testSet.
      May contain any string of characters; intended for human readers.
    - name (required) - the name of this testSet, which must be a name
      unique among the names of testSet elements within the enclosing
      testSuite.
    - version (optional) - a list of version tokens indicating versions and
      features for which at least some tests in the test set are
      applicable. Any processor or processor configuration which supports
      any of the tokens given should run the tests. Processors which
      support none of the named features can skip the entire test set
      without loss. If no version value is given, or if the value is the
      empty string, all processors should run the tests. Logically, the
      tokens given in the version attribute should all also be included in
      the version attribute [if any] of any testSuite including this test
      set. And similarly the version attribute on a testSet element should
      include all the tokens used on any testGroup, schemaTest, or
      instanceTest in the test set, and no others. Otherwise processors may
      skip test sets they ought to run. This logical rule is not
      necessarily enforced, however, by the schema for this vocabulary.

    Two child elements may optionally be present:

    - annotation - zero or more instances of general documentation.
    - testGroup - a set of testGroup elements, each of which defines a
      group of closely related tests. No two testGroup elements in the same
      testSet may have the same name.
    """

    class Meta:
        name = "testSet"
        namespace = "http://www.w3.org/XML/2004/xml-schema-test-suite/"

    annotation: list[Annotation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    test_group: list[TestGroup] = field(
        default_factory=list,
        metadata={
            "name": "testGroup",
            "type": "Element",
        },
    )
    contributor: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: list[KnownToken | Decimal | str] = field(
        default_factory=list,
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )
