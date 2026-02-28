# SNMP MIB module (CISCO-VOICE-URI-CLASS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-URI-CLASS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:52 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVoiceUriClassMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999)
)
if mibBuilder.loadTexts:
    ciscoVoiceUriClassMIB.setRevisions(
        ("2002-10-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceUriClassMIB.setLastUpdated("200210100000Z")
if mibBuilder.loadTexts:
    ciscoVoiceUriClassMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceUriClassMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceUriClassMIB.setDescription("This MIB provides information about Voice URI classes that are used to select Dial Peers based on URI's. A Voice URI class contains a set of configurations that is used to match a Voice URI. URI - Uniform Resource Indicator URL - Uniform Resource Locator regex - regular expression RFC 2543 - SIP: Session Initiation Protocol RFC 2806 - URLs for Telephone Calls")


# Types definitions


# TEXTUAL-CONVENTIONS



class CvUriClassTagIndex(TextualConvention, OctetString):
    status = "current"
    displayHint = "32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "A Voice URI class tag. This is a value used to uniquely identify each Voice URI class in the system."


class CvUriClassTag(TextualConvention, OctetString):
    status = "current"
    displayHint = "32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CvUriClassTagIndex convention. This extension allows zero-length strings to be used for tags. Examples of usage of zero-length strings as tags might include situations where none of the Voice URI classes need to be referenced."


class CvUriClassPattern(TextualConvention, OctetString):
    status = "current"
    displayHint = "32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "A regular expression pattern that is configured in the voice URI classes. The default value is a zero-length string. Any pattern set to this default value is not used for matching with the URI"


class CvUriClassPreference(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )

    if mibBuilder.loadTexts:
        description = "Preference for a field in the URI. Lower number indicates higher preference. The preference is used to break ties when more than one class matches a given URI. The class, which has the longest match for a field with the highest preference is given higher priority."


# MIB Managed Objects in the order of their OIDs

_CvUriClassMIBNotifications_ObjectIdentity = ObjectIdentity
cvUriClassMIBNotifications = _CvUriClassMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 0)
)
_CvUriClassMIBObjects_ObjectIdentity = ObjectIdentity
cvUriClassMIBObjects = _CvUriClassMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1)
)
_CvUriClass_ObjectIdentity = ObjectIdentity
cvUriClass = _CvUriClass_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1)
)
_CvUriClassCfgTable_Object = MibTable
cvUriClassCfgTable = _CvUriClassCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvUriClassCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassCfgTable.setDescription("The table contains generic Voice URI class information.")
_CvUriClassCfgEntry_Object = MibTableRow
cvUriClassCfgEntry = _CvUriClassCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 1, 1)
)
cvUriClassCfgEntry.setIndexNames(
    (1, "CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgTag"),
)
if mibBuilder.loadTexts:
    cvUriClassCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassCfgEntry.setDescription("A single Voice URI class. The creation of this entry will result in the automatic creation of a corresponding 'cvUriClassCfgType' URI class entry and a cvCommonUriClassCfgEntry.")
_CvUriClassCfgTag_Type = CvUriClassTagIndex
_CvUriClassCfgTag_Object = MibTableColumn
cvUriClassCfgTag = _CvUriClassCfgTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 1, 1, 1),
    _CvUriClassCfgTag_Type()
)
cvUriClassCfgTag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvUriClassCfgTag.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassCfgTag.setDescription("A name that uniquely identifies a Voice URI class in the system.")


class _CvUriClassCfgType_Type(Integer32):
    """Custom type cvUriClassCfgType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sip", 1),
          ("tel", 2))
    )


_CvUriClassCfgType_Type.__name__ = "Integer32"
_CvUriClassCfgType_Object = MibTableColumn
cvUriClassCfgType = _CvUriClassCfgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 1, 1, 2),
    _CvUriClassCfgType_Type()
)
cvUriClassCfgType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvUriClassCfgType.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassCfgType.setDescription("Specifies the type of Voice URI class. The type is the schema of the URI's, which this class is configured to match. sip - Voice URI class to match sip: URI's (RFC 2543) tel - Voice URI class to match tel: URI's (RFC 2806) Once created this object cannot be modified.")
_CvUriClassCfgStatus_Type = RowStatus
_CvUriClassCfgStatus_Object = MibTableColumn
cvUriClassCfgStatus = _CvUriClassCfgStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 1, 1, 3),
    _CvUriClassCfgStatus_Type()
)
cvUriClassCfgStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvUriClassCfgStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassCfgStatus.setDescription("This object is used to create, modify or delete a row in this table. A row can be deleted or modified regardless of its current state. When the row is created with createAndWait, it is placed in notInService state, until such time when either the state is changed to active, or the row is deleted.")
_CvSIPUriClassCfgTable_Object = MibTable
cvSIPUriClassCfgTable = _CvSIPUriClassCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvSIPUriClassCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgTable.setDescription("The table contains information related to sip: schema-specific Voice URI classes.")
_CvSIPUriClassCfgEntry_Object = MibTableRow
cvSIPUriClassCfgEntry = _CvSIPUriClassCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 2, 1)
)
cvSIPUriClassCfgEntry.setIndexNames(
    (1, "CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgTag"),
)
if mibBuilder.loadTexts:
    cvSIPUriClassCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgEntry.setDescription("A single sip: schema-specific Voice URI class. This entry is created automatically when a cvUriClassCfgEntry of cvUriClassCfgType(1) is created. The manager cannot create this entry.")


class _CvSIPUriClassCfgUserIDPattern_Type(CvUriClassPattern):
    """Custom type cvSIPUriClassCfgUserIDPattern based on CvUriClassPattern"""
    defaultValue = OctetString("")


_CvSIPUriClassCfgUserIDPattern_Type.__name__ = "CvUriClassPattern"
_CvSIPUriClassCfgUserIDPattern_Object = MibTableColumn
cvSIPUriClassCfgUserIDPattern = _CvSIPUriClassCfgUserIDPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 2, 1, 1),
    _CvSIPUriClassCfgUserIDPattern_Type()
)
cvSIPUriClassCfgUserIDPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgUserIDPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgUserIDPattern.setDescription("A regular expression to match the user-id in a sip: URI. If this object is set to a zero-length string it is not used for matching with the URI. This object cannot be set if cvCommonUriClassCfgURIPattern is also set.")


class _CvSIPUriClassCfgHostPattern_Type(CvUriClassPattern):
    """Custom type cvSIPUriClassCfgHostPattern based on CvUriClassPattern"""
    defaultValue = OctetString("")


_CvSIPUriClassCfgHostPattern_Type.__name__ = "CvUriClassPattern"
_CvSIPUriClassCfgHostPattern_Object = MibTableColumn
cvSIPUriClassCfgHostPattern = _CvSIPUriClassCfgHostPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 2, 1, 2),
    _CvSIPUriClassCfgHostPattern_Type()
)
cvSIPUriClassCfgHostPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgHostPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgHostPattern.setDescription("A regular expression to match the host portion in a sip: URI. If this object is set to a zero-length string it is not used for matching with the URI. This object cannot be set if cvCommonUriClassCfgURIPattern is also set.")


class _CvSIPUriClassCfgPhoneCtxtPattern_Type(CvUriClassPattern):
    """Custom type cvSIPUriClassCfgPhoneCtxtPattern based on CvUriClassPattern"""
    defaultValue = OctetString("")


_CvSIPUriClassCfgPhoneCtxtPattern_Type.__name__ = "CvUriClassPattern"
_CvSIPUriClassCfgPhoneCtxtPattern_Object = MibTableColumn
cvSIPUriClassCfgPhoneCtxtPattern = _CvSIPUriClassCfgPhoneCtxtPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 2, 1, 3),
    _CvSIPUriClassCfgPhoneCtxtPattern_Type()
)
cvSIPUriClassCfgPhoneCtxtPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgPhoneCtxtPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvSIPUriClassCfgPhoneCtxtPattern.setDescription("A regular expression to match the phone-context attribute in a sip: URI. If this object is set to a zero-length string it is not used for matching with the URI. This object cannot be set if cvCommonUriClassCfgURIPattern is also set.")
_CvTELUriClassCfgTable_Object = MibTable
cvTELUriClassCfgTable = _CvTELUriClassCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cvTELUriClassCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvTELUriClassCfgTable.setDescription("The table contains information related to tel: schema-specific Voice URI classes.")
_CvTELUriClassCfgEntry_Object = MibTableRow
cvTELUriClassCfgEntry = _CvTELUriClassCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 3, 1)
)
cvTELUriClassCfgEntry.setIndexNames(
    (1, "CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgTag"),
)
if mibBuilder.loadTexts:
    cvTELUriClassCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvTELUriClassCfgEntry.setDescription("A single sip: schema-specific Voice URI class. This entry is created automatically when a cvUriClassCfgEntry of cvUriClassCfgType(2) is created. The manager cannot create this entry.")


class _CvTELUriClassCfgPhoneNumPattern_Type(CvUriClassPattern):
    """Custom type cvTELUriClassCfgPhoneNumPattern based on CvUriClassPattern"""
    defaultValue = OctetString("")


_CvTELUriClassCfgPhoneNumPattern_Type.__name__ = "CvUriClassPattern"
_CvTELUriClassCfgPhoneNumPattern_Object = MibTableColumn
cvTELUriClassCfgPhoneNumPattern = _CvTELUriClassCfgPhoneNumPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 3, 1, 1),
    _CvTELUriClassCfgPhoneNumPattern_Type()
)
cvTELUriClassCfgPhoneNumPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvTELUriClassCfgPhoneNumPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvTELUriClassCfgPhoneNumPattern.setDescription("A regular expression to match the phone number portion in a tel: URI. If this object is set to a zero-length string it is not used for matching with the URI. This object cannot be set if cvCommonUriClassCfgURIPattern is also set.")


class _CvTELUriClassCfgPhoneCtxtPattern_Type(CvUriClassPattern):
    """Custom type cvTELUriClassCfgPhoneCtxtPattern based on CvUriClassPattern"""
    defaultValue = OctetString("")


_CvTELUriClassCfgPhoneCtxtPattern_Type.__name__ = "CvUriClassPattern"
_CvTELUriClassCfgPhoneCtxtPattern_Object = MibTableColumn
cvTELUriClassCfgPhoneCtxtPattern = _CvTELUriClassCfgPhoneCtxtPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 3, 1, 2),
    _CvTELUriClassCfgPhoneCtxtPattern_Type()
)
cvTELUriClassCfgPhoneCtxtPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvTELUriClassCfgPhoneCtxtPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvTELUriClassCfgPhoneCtxtPattern.setDescription("A regular expression to match the phone-context attribute in a tel: URI. If this object is set to a zero-length string it is not used for matching with the URI. This object cannot be set if cvCommonUriClassCfgURIPattern is also set.")
_CvCommonUriClassCfgTable_Object = MibTable
cvCommonUriClassCfgTable = _CvCommonUriClassCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cvCommonUriClassCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvCommonUriClassCfgTable.setDescription("The table contains common configuration information specific to the Voice URI classes.")
_CvCommonUriClassCfgEntry_Object = MibTableRow
cvCommonUriClassCfgEntry = _CvCommonUriClassCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 4, 1)
)
cvCommonUriClassCfgEntry.setIndexNames(
    (1, "CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgTag"),
)
if mibBuilder.loadTexts:
    cvCommonUriClassCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvCommonUriClassCfgEntry.setDescription("A single sip: schema-specific Voice URI class. This entry is created automatically when a cvUriClassCfgEntry is created. The manager cannot create this entry.")


class _CvCommonUriClassCfgURIPattern_Type(OctetString):
    """Custom type cvCommonUriClassCfgURIPattern based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CvCommonUriClassCfgURIPattern_Type.__name__ = "OctetString"
_CvCommonUriClassCfgURIPattern_Object = MibTableColumn
cvCommonUriClassCfgURIPattern = _CvCommonUriClassCfgURIPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 1, 4, 1, 1),
    _CvCommonUriClassCfgURIPattern_Type()
)
cvCommonUriClassCfgURIPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvCommonUriClassCfgURIPattern.setStatus("current")
if mibBuilder.loadTexts:
    cvCommonUriClassCfgURIPattern.setDescription("A regular expression to match an entire URI. If this object is set to a zero-length string it is not used for matching with the URI. This object is mutually exclusive with patterns that match specific fields from the URI e.g., cvSIPUriClassCfgUserIDPattern, or cvSIPUriClassCfgPhonePattern. If more than one class matches a URI, the classes that matched with the URI based on this pattern, are given the least priority amongst matching classes.")
_CvUriClassSIPGeneralConfig_ObjectIdentity = ObjectIdentity
cvUriClassSIPGeneralConfig = _CvUriClassSIPGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 2)
)


class _CvUriClassSIPHostPreference_Type(CvUriClassPreference):
    """Custom type cvUriClassSIPHostPreference based on CvUriClassPreference"""
    defaultValue = 1


_CvUriClassSIPHostPreference_Type.__name__ = "CvUriClassPreference"
_CvUriClassSIPHostPreference_Object = MibScalar
cvUriClassSIPHostPreference = _CvUriClassSIPHostPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 2, 1),
    _CvUriClassSIPHostPreference_Type()
)
cvUriClassSIPHostPreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvUriClassSIPHostPreference.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassSIPHostPreference.setDescription("Preference assigned to the match length resulting from a match of cvSIPUriClassCfgHostPattern against the host portion of a sip: URI.")


class _CvUriClassSIPUserIDPreference_Type(CvUriClassPreference):
    """Custom type cvUriClassSIPUserIDPreference based on CvUriClassPreference"""
    defaultValue = 2


_CvUriClassSIPUserIDPreference_Type.__name__ = "CvUriClassPreference"
_CvUriClassSIPUserIDPreference_Object = MibScalar
cvUriClassSIPUserIDPreference = _CvUriClassSIPUserIDPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 1, 2, 2),
    _CvUriClassSIPUserIDPreference_Type()
)
cvUriClassSIPUserIDPreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvUriClassSIPUserIDPreference.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassSIPUserIDPreference.setDescription("Preference assigned to the match length resulting from a match of cvSIPUriClassCfgUserIDPattern against the user-id portion of a sip: URI.")
_CvUriClassMIBConformance_ObjectIdentity = ObjectIdentity
cvUriClassMIBConformance = _CvUriClassMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 2)
)
_CvUriClassMIBCompliances_ObjectIdentity = ObjectIdentity
cvUriClassMIBCompliances = _CvUriClassMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 2, 1)
)
_CvUriClassMIBGroups_ObjectIdentity = ObjectIdentity
cvUriClassMIBGroups = _CvUriClassMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 2, 2)
)

# Managed Objects groups

cvUriClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 2, 2, 1)
)
cvUriClassGroup.setObjects(
      *(("CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgType"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvUriClassCfgStatus"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvSIPUriClassCfgUserIDPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvSIPUriClassCfgHostPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvSIPUriClassCfgPhoneCtxtPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvTELUriClassCfgPhoneNumPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvTELUriClassCfgPhoneCtxtPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvCommonUriClassCfgURIPattern"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvUriClassSIPHostPreference"),
        ("CISCO-VOICE-URI-CLASS-MIB", "cvUriClassSIPUserIDPreference"))
)
if mibBuilder.loadTexts:
    cvUriClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvUriClassGroup.setDescription("A collection of objects providing the general Voice URI Class configuration capability.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvUriClassMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 99999999, 2, 1, 1)
)
cvUriClassMIBCompliance.setObjects(
    ("CISCO-VOICE-URI-CLASS-MIB", "cvUriClassGroup")
)
if mibBuilder.loadTexts:
    cvUriClassMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvUriClassMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO VOICE URI CLASS MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-URI-CLASS-MIB",
    **{"CvUriClassTagIndex": CvUriClassTagIndex,
       "CvUriClassTag": CvUriClassTag,
       "CvUriClassPattern": CvUriClassPattern,
       "CvUriClassPreference": CvUriClassPreference,
       "ciscoVoiceUriClassMIB": ciscoVoiceUriClassMIB,
       "cvUriClassMIBNotifications": cvUriClassMIBNotifications,
       "cvUriClassMIBObjects": cvUriClassMIBObjects,
       "cvUriClass": cvUriClass,
       "cvUriClassCfgTable": cvUriClassCfgTable,
       "cvUriClassCfgEntry": cvUriClassCfgEntry,
       "cvUriClassCfgTag": cvUriClassCfgTag,
       "cvUriClassCfgType": cvUriClassCfgType,
       "cvUriClassCfgStatus": cvUriClassCfgStatus,
       "cvSIPUriClassCfgTable": cvSIPUriClassCfgTable,
       "cvSIPUriClassCfgEntry": cvSIPUriClassCfgEntry,
       "cvSIPUriClassCfgUserIDPattern": cvSIPUriClassCfgUserIDPattern,
       "cvSIPUriClassCfgHostPattern": cvSIPUriClassCfgHostPattern,
       "cvSIPUriClassCfgPhoneCtxtPattern": cvSIPUriClassCfgPhoneCtxtPattern,
       "cvTELUriClassCfgTable": cvTELUriClassCfgTable,
       "cvTELUriClassCfgEntry": cvTELUriClassCfgEntry,
       "cvTELUriClassCfgPhoneNumPattern": cvTELUriClassCfgPhoneNumPattern,
       "cvTELUriClassCfgPhoneCtxtPattern": cvTELUriClassCfgPhoneCtxtPattern,
       "cvCommonUriClassCfgTable": cvCommonUriClassCfgTable,
       "cvCommonUriClassCfgEntry": cvCommonUriClassCfgEntry,
       "cvCommonUriClassCfgURIPattern": cvCommonUriClassCfgURIPattern,
       "cvUriClassSIPGeneralConfig": cvUriClassSIPGeneralConfig,
       "cvUriClassSIPHostPreference": cvUriClassSIPHostPreference,
       "cvUriClassSIPUserIDPreference": cvUriClassSIPUserIDPreference,
       "cvUriClassMIBConformance": cvUriClassMIBConformance,
       "cvUriClassMIBCompliances": cvUriClassMIBCompliances,
       "cvUriClassMIBCompliance": cvUriClassMIBCompliance,
       "cvUriClassMIBGroups": cvUriClassMIBGroups,
       "cvUriClassGroup": cvUriClassGroup}
)
