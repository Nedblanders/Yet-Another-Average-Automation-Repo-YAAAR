# SNMP MIB module (CISCO-CIDS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CIDS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:53 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoIpProtocol,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol",
    "Unsigned64")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCidsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383)
)
if mibBuilder.loadTexts:
    ciscoCidsMIB.setRevisions(
        ("2013-08-08 00:00",
         "2008-06-26 00:00",
         "2006-03-02 00:00",
         "2005-10-10 00:00",
         "2003-12-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCidsMIB.setLastUpdated("201308090000Z")
if mibBuilder.loadTexts:
    ciscoCidsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCidsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-netranger@cisco.com")
if mibBuilder.loadTexts:
    ciscoCidsMIB.setDescription("Cisco Intrusion Detection System MIB. Provides trap definitions for the evAlert and evError elements of the IDIOM (Intrusion Detection and Operations Messages) document and read support for the Intrusion Detection System (sensor) health information, such as if the sensor is in a memory critical stage.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CidsHealthStatusColor(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("green", 1),
          ("yellow", 2),
          ("red", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value which identifies the status colors for health related statistics. The colors are chosen since they are commonly used in health dashboards when visualizing the status of a component and should generally be understood. green Indicates sensor health status is good and currently no issues. yellow Indicates degrade in health status. please monitor closely until the status changes back to green. red A problem has occurred and the status is unhealthy immediate attention is needed."


class CidsApplicationStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("notResponding", 1),
          ("notRunning", 2),
          ("processingTransaction", 3),
          ("reconfiguring", 4),
          ("running", 5),
          ("starting", 6),
          ("stopping", 7),
          ("unknown", 8),
          ("upgradeInprogress", 9))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value which identifies the status values that are possible for a process. notResponding The process is no longer responding and may be down. notRunning The process is not currently running. processingTransaction The process is currently processing a control transaction. reconfiguring The configuration for this process is being changed. running The process is up and running. starting The process is starting and will be up and running momentarily. stopping The process is currently being shut down. unknown Unable to determine the current process status. upgradeInprogress The process is currently being upgraded."


class CidsErrorCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("errAuthenticationTokenExpired", 1),
          ("errConfigCollision", 2),
          ("errInUse", 3),
          ("errInvalidDocument", 4),
          ("errLimitExceeded", 5),
          ("errNotAvailable", 6),
          ("errNotFound", 7),
          ("errNotSupported", 8),
          ("errPermissionDenied", 9),
          ("errSyslog", 10),
          ("errSystemError", 11),
          ("errTransport", 12),
          ("errUnacceptableValue", 13),
          ("errUnclassified", 14),
          ("errWarning", 15),
          ("errEngineBuildFailed", 16))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value which identifies the general category of error that occurred. errAuthenticationTokenExpired The requested action could not be carried out because the requestor has provided an authentication token (e.g. password) that has expired. errConfigCollision The value of the config-token request parameter in a setComponentConfig control transaction request does not match the current configuration document on the target host. Typically this indicates that the configuration on the target host has been modified by another user. errInUse The requested action could not be completed because it requires access to a resource that is in use. errInvalidDocument The request contained a document that was not well-formed, contained an incorrect root element, or contained additional elements or attributes that are not permitted by the lax IDIOM schema. errLimitExceeded The requested action could not be completed because it would create a resource that would exceed a system resource limit. errNotAvailable The requested action is supported but cannot be performed due to the current configuration of the target host. errNotFound A resource specified in the request does not exist. errNotSupported The requested action is not supported on the target host. errPermissionDenied The requestor does not have a sufficiently high authorization level to perform the requested action. errSyslog Used to convey messages of interest from the host system's syslog. errSystemError A system error occurred, such as an out-of-memory condition, disk access error, etc. errTransport The requested action could not be carried out because of a communications failure with another host that is involved in the action. errUnacceptableValue The request document was valid but contained one or more values that could not be accepted because they either: (1) conflict with other values in the same document or (2) are not acceptable due to the current state of the system. errUnclassified Used to convey an unclassified error condition. errWarning Used to convey a software warning condition detected by an application running on the host system. errEngineBuildFailed The system failed to build an intrusion detection engine."


class CidsTargetValue(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("zeroValue", 1),
          ("low", 2),
          ("medium", 3),
          ("high", 4),
          ("missionCritical", 5))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value which identifies the asset value associated with a target. zeroValue Target has zero perceived value to the network. low Target has low perceived value to the network. medium Target has medium perceived value to the network. high Target has high perceived value to the network. missionCritical Target is a mission critical component in the network."


class CidsAttackRelevance(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("relevant", 1),
          ("notRelevant", 2),
          ("unknown", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value which identifies an attack's relevance to its target. relevant The attack is relevant to the target. notRelevant The attack is not relevant to the target. unknown The relevancy of the attack is unknown."


# MIB Managed Objects in the order of their OIDs

_CiscoCidsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCidsMIBNotifs = _CiscoCidsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 0)
)
_CiscoCidsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCidsMIBObjects = _CiscoCidsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1)
)
_CidsGeneral_ObjectIdentity = ObjectIdentity
cidsGeneral = _CidsGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1)
)
_CidsGeneralEventId_Type = Unsigned64
_CidsGeneralEventId_Object = MibScalar
cidsGeneralEventId = _CidsGeneralEventId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 1),
    _CidsGeneralEventId_Type()
)
cidsGeneralEventId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralEventId.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralEventId.setDescription("Identifies the sequence number of an event. This value needs to be unique within the scope of the originating host.")
_CidsGeneralLocalTime_Type = DateAndTime
_CidsGeneralLocalTime_Object = MibScalar
cidsGeneralLocalTime = _CidsGeneralLocalTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 2),
    _CidsGeneralLocalTime_Type()
)
cidsGeneralLocalTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralLocalTime.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralLocalTime.setDescription("The local time on the Cisco intrusion detection system sensor when the alert was generated.")
_CidsGeneralUTCTime_Type = DateAndTime
_CidsGeneralUTCTime_Object = MibScalar
cidsGeneralUTCTime = _CidsGeneralUTCTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 3),
    _CidsGeneralUTCTime_Type()
)
cidsGeneralUTCTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralUTCTime.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralUTCTime.setDescription("The UTC time on the Cisco intrusion detection system sensor when the alert was generated.")
_CidsGeneralOriginatorHostId_Type = SnmpAdminString
_CidsGeneralOriginatorHostId_Object = MibScalar
cidsGeneralOriginatorHostId = _CidsGeneralOriginatorHostId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 4),
    _CidsGeneralOriginatorHostId_Type()
)
cidsGeneralOriginatorHostId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorHostId.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorHostId.setDescription("A globally unique identifier for a Cids host. Could be a host name or an IP address.")
_CidsGeneralOriginatorAppName_Type = SnmpAdminString
_CidsGeneralOriginatorAppName_Object = MibScalar
cidsGeneralOriginatorAppName = _CidsGeneralOriginatorAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 5),
    _CidsGeneralOriginatorAppName_Type()
)
cidsGeneralOriginatorAppName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorAppName.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorAppName.setDescription("The optional generic name of a Cids application.")
_CidsGeneralOriginatorAppId_Type = SnmpAdminString
_CidsGeneralOriginatorAppId_Object = MibScalar
cidsGeneralOriginatorAppId = _CidsGeneralOriginatorAppId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 6),
    _CidsGeneralOriginatorAppId_Type()
)
cidsGeneralOriginatorAppId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorAppId.setStatus("current")
if mibBuilder.loadTexts:
    cidsGeneralOriginatorAppId.setDescription("The optional id of this instance of the application. Typically the process id (pid).")


class _CidsNotificationsEnabled_Type(TruthValue):
    """Custom type cidsNotificationsEnabled based on TruthValue"""
    defaultValue = 2


_CidsNotificationsEnabled_Type.__name__ = "TruthValue"
_CidsNotificationsEnabled_Object = MibScalar
cidsNotificationsEnabled = _CidsNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 1, 7),
    _CidsNotificationsEnabled_Type()
)
cidsNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cidsNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cidsNotificationsEnabled.setDescription("Indicates whether notifications will or will not be sent when an event is generated by the device.")
_CidsAlert_ObjectIdentity = ObjectIdentity
cidsAlert = _CidsAlert_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2)
)
_CidsAlertSeverity_Type = SnmpAdminString
_CidsAlertSeverity_Object = MibScalar
cidsAlertSeverity = _CidsAlertSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 1),
    _CidsAlertSeverity_Type()
)
cidsAlertSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSeverity.setDescription("The severity associated with a Cids signature (informational, low, medium or high for example).")
_CidsAlertAlarmTraits_Type = Unsigned32
_CidsAlertAlarmTraits_Object = MibScalar
cidsAlertAlarmTraits = _CidsAlertAlarmTraits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 2),
    _CidsAlertAlarmTraits_Type()
)
cidsAlertAlarmTraits.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertAlarmTraits.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertAlarmTraits.setDescription("The alarm traits is an unsigned 16-bit integer representing the value of the 16 user-defined alarm traits specified in the configuration for the signature that triggered the alert. The alarmTraits bits are used to classify signatures into user-defined categories or groups.")


class _CidsAlertSignature_Type(SnmpAdminString):
    """Custom type cidsAlertSignature based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsAlertSignature_Type.__name__ = "SnmpAdminString"
_CidsAlertSignature_Object = MibScalar
cidsAlertSignature = _CidsAlertSignature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 3),
    _CidsAlertSignature_Type()
)
cidsAlertSignature.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSignature.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSignature.setDescription("Content is a string containing details about the signature that fired, without any specifics tied to this instance of the alert. The cidsAlertSignatureSigName, cidsAlertSignatureSigId and cidsAlertSignatureSubSigId attributes define the signature that triggered this Alert.")


class _CidsAlertSignatureSigName_Type(SnmpAdminString):
    """Custom type cidsAlertSignatureSigName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsAlertSignatureSigName_Type.__name__ = "SnmpAdminString"
_CidsAlertSignatureSigName_Object = MibScalar
cidsAlertSignatureSigName = _CidsAlertSignatureSigName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 4),
    _CidsAlertSignatureSigName_Type()
)
cidsAlertSignatureSigName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSignatureSigName.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSignatureSigName.setDescription("The name of the Intrusion detection signature that triggered this event.")
_CidsAlertSignatureSigId_Type = Unsigned32
_CidsAlertSignatureSigId_Object = MibScalar
cidsAlertSignatureSigId = _CidsAlertSignatureSigId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 5),
    _CidsAlertSignatureSigId_Type()
)
cidsAlertSignatureSigId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSignatureSigId.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSignatureSigId.setDescription("The ID of the Intrusion detection signature that triggered this event. The ID combines with the cidsAlertSignatureSubSigId to create a unique key that identifies the signature that generated this event.")
_CidsAlertSignatureSubSigId_Type = Unsigned32
_CidsAlertSignatureSubSigId_Object = MibScalar
cidsAlertSignatureSubSigId = _CidsAlertSignatureSubSigId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 6),
    _CidsAlertSignatureSubSigId_Type()
)
cidsAlertSignatureSubSigId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSignatureSubSigId.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSignatureSubSigId.setDescription("The optional Sub ID of the Intrusion detection signature that triggered this event. The Sub ID combines with the cidsAlertSignatureSigId to create a unique key that identifies the signature that generated this event.")


class _CidsAlertSignatureVersion_Type(SnmpAdminString):
    """Custom type cidsAlertSignatureVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsAlertSignatureVersion_Type.__name__ = "SnmpAdminString"
_CidsAlertSignatureVersion_Object = MibScalar
cidsAlertSignatureVersion = _CidsAlertSignatureVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 7),
    _CidsAlertSignatureVersion_Type()
)
cidsAlertSignatureVersion.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSignatureVersion.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSignatureVersion.setDescription("The optional version attribute defines the version number of the signature update in which the triggering signature was introduced or was last modified. Example: 4.1(1.1)S47(0.1)")
_CidsAlertSummary_Type = Unsigned32
_CidsAlertSummary_Object = MibScalar
cidsAlertSummary = _CidsAlertSummary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 8),
    _CidsAlertSummary_Type()
)
cidsAlertSummary.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSummary.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSummary.setDescription("Optional, if present, specifies that this is a summary alert, representing one or more alerts with common characteristics. The numeric value indicates the number of times the signature fired since the last summary alert with a matching 'initialAlert' attribute value. The first and all subsequent summary alerts in a sequence will use the eventId of a previous non-summary evAlert in the initialAlert attribute value. All alerts represented by the summary alert share the same signature and sub-signature id. The summaryType attribute defines the common characteristic(s) of all alerts in the summary. The 'final' attribute indicates whether this is the last evAlert containing the same value in the 'initialAlert' attribute. The 'final' attribute may be omitted if and only if its value is false.")


class _CidsAlertSummaryType_Type(SnmpAdminString):
    """Custom type cidsAlertSummaryType based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_CidsAlertSummaryType_Type.__name__ = "SnmpAdminString"
_CidsAlertSummaryType_Object = MibScalar
cidsAlertSummaryType = _CidsAlertSummaryType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 9),
    _CidsAlertSummaryType_Type()
)
cidsAlertSummaryType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSummaryType.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSummaryType.setDescription("Common characteristics shared by all non-summary alerts included in a summary alert.")
_CidsAlertSummaryFinal_Type = TruthValue
_CidsAlertSummaryFinal_Object = MibScalar
cidsAlertSummaryFinal = _CidsAlertSummaryFinal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 10),
    _CidsAlertSummaryFinal_Type()
)
cidsAlertSummaryFinal.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSummaryFinal.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSummaryFinal.setDescription("The optional 'final' attribute indicates whether this is the last evAlert containing the same value in the 'initialAlert' attribute. The 'final' attribute may be omitted if and only if its value is false.")
_CidsAlertSummaryInitialAlert_Type = Unsigned64
_CidsAlertSummaryInitialAlert_Object = MibScalar
cidsAlertSummaryInitialAlert = _CidsAlertSummaryInitialAlert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 11),
    _CidsAlertSummaryInitialAlert_Type()
)
cidsAlertSummaryInitialAlert.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertSummaryInitialAlert.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertSummaryInitialAlert.setDescription("Serial number for the initial alert, which is guaranteed unique within the scope of the originating host.")


class _CidsAlertInterfaceGroup_Type(Integer32):
    """Custom type cidsAlertInterfaceGroup based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CidsAlertInterfaceGroup_Type.__name__ = "Integer32"
_CidsAlertInterfaceGroup_Object = MibScalar
cidsAlertInterfaceGroup = _CidsAlertInterfaceGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 12),
    _CidsAlertInterfaceGroup_Type()
)
cidsAlertInterfaceGroup.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertInterfaceGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cidsAlertInterfaceGroup.setDescription("This object indicates an optional numeric identifier for a sniffing interface group on this host.")


class _CidsAlertVlan_Type(Unsigned32):
    """Custom type cidsAlertVlan based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CidsAlertVlan_Type.__name__ = "Unsigned32"
_CidsAlertVlan_Object = MibScalar
cidsAlertVlan = _CidsAlertVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 13),
    _CidsAlertVlan_Type()
)
cidsAlertVlan.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertVlan.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertVlan.setDescription("An optional numeric identifier for a vlan. Identifies the vlan that uses the number in ISL or 802.3.1q headers.")
_CidsAlertVictimContext_Type = SnmpAdminString
_CidsAlertVictimContext_Object = MibScalar
cidsAlertVictimContext = _CidsAlertVictimContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 14),
    _CidsAlertVictimContext_Type()
)
cidsAlertVictimContext.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertVictimContext.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertVictimContext.setDescription("Optional Base64-encoded representation of the stream data that was sourced by the victim.")
_CidsAlertAttackerContext_Type = SnmpAdminString
_CidsAlertAttackerContext_Object = MibScalar
cidsAlertAttackerContext = _CidsAlertAttackerContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 15),
    _CidsAlertAttackerContext_Type()
)
cidsAlertAttackerContext.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertAttackerContext.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertAttackerContext.setDescription("Optional Base64-encoded representation of the stream data that was sourced by the Attacker.")
_CidsAlertAttackerAddress_Type = SnmpAdminString
_CidsAlertAttackerAddress_Object = MibScalar
cidsAlertAttackerAddress = _CidsAlertAttackerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 16),
    _CidsAlertAttackerAddress_Type()
)
cidsAlertAttackerAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertAttackerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertAttackerAddress.setDescription("Optional IP address and ports on a monitored interface. The 'locality' attribute is a string that indicates the relative location of the IP address within the network mapping, such as whether the address falls within the address range of a protected network. The optional 'proxy' attribute is 'true' if the sensor has reason to suspect that the address given is not the address of the true attacker. This could be a the result of address spoofing or because the host has been compromised and is acting as a 'zombie'. The 'proxy' attribute may be omitted if and only if its value is false.")
_CidsAlertVictimAddress_Type = SnmpAdminString
_CidsAlertVictimAddress_Object = MibScalar
cidsAlertVictimAddress = _CidsAlertVictimAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 17),
    _CidsAlertVictimAddress_Type()
)
cidsAlertVictimAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertVictimAddress.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertVictimAddress.setDescription("Optional IP address and ports on a monitored interface. The 'locality' attribute is a string that indicates the relative location of the IP address within the network mapping, such as whether the address falls within the address range of a protected network. The 'osIdSource' attribute represents the method that the operating system of the victim was identified. The 'osType' attribute represents the operating system of the target system. The 'osRelevance' attribute represents the relevance of an attack on the operating system.")
_CidsAlertIpLoggingActivated_Type = TruthValue
_CidsAlertIpLoggingActivated_Object = MibScalar
cidsAlertIpLoggingActivated = _CidsAlertIpLoggingActivated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 18),
    _CidsAlertIpLoggingActivated_Type()
)
cidsAlertIpLoggingActivated.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertIpLoggingActivated.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertIpLoggingActivated.setDescription("Indicates whether IP logging has been activated as the result of the alert. A separate evIpLogStatus event will be generated when logging has been completed. The evIpLogStatus event contains the URL where the log results may be obtained. This element may be omitted if and only if its value is false.")
_CidsAlertTcpResetSent_Type = TruthValue
_CidsAlertTcpResetSent_Object = MibScalar
cidsAlertTcpResetSent = _CidsAlertTcpResetSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 19),
    _CidsAlertTcpResetSent_Type()
)
cidsAlertTcpResetSent.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertTcpResetSent.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertTcpResetSent.setDescription("Indicates whether a attempt was made to reset a tcp connection as the result of the alert. The addresses and ports affected must be implied from the information contained in the participant elements of the evAlert. This element may be omitted if and only if its value is false.")
_CidsAlertShunRequested_Type = TruthValue
_CidsAlertShunRequested_Object = MibScalar
cidsAlertShunRequested = _CidsAlertShunRequested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 20),
    _CidsAlertShunRequested_Type()
)
cidsAlertShunRequested.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertShunRequested.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertShunRequested.setDescription("Indicates whether an IP address or tcp connection has been requested to be shunned as a result of the alert. Details about the addresses and ports involved in the shun can be obtained from evNacStatus events sent by the Network Access Controller application. This element may be omitted if and only if its value is false.")
_CidsAlertDetails_Type = SnmpAdminString
_CidsAlertDetails_Object = MibScalar
cidsAlertDetails = _CidsAlertDetails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 21),
    _CidsAlertDetails_Type()
)
cidsAlertDetails.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDetails.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDetails.setDescription("Textual details about the specific alert instance, not just the signature.")
_CidsAlertIpLogId_Type = SnmpAdminString
_CidsAlertIpLogId_Object = MibScalar
cidsAlertIpLogId = _CidsAlertIpLogId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 22),
    _CidsAlertIpLogId_Type()
)
cidsAlertIpLogId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertIpLogId.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertIpLogId.setDescription("IP log identifiers for IP logs that were added as the result of this alert.")
_CidsThreatResponseStatus_Type = SnmpAdminString
_CidsThreatResponseStatus_Object = MibScalar
cidsThreatResponseStatus = _CidsThreatResponseStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 23),
    _CidsThreatResponseStatus_Type()
)
cidsThreatResponseStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsThreatResponseStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsThreatResponseStatus.setDescription("A brief textual description of the status of the alarm given by the Cisco Systems Threat Response engine.")


class _CidsThreatResponseSeverity_Type(Integer32):
    """Custom type cidsThreatResponseSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CidsThreatResponseSeverity_Type.__name__ = "Integer32"
_CidsThreatResponseSeverity_Object = MibScalar
cidsThreatResponseSeverity = _CidsThreatResponseSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 24),
    _CidsThreatResponseSeverity_Type()
)
cidsThreatResponseSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsThreatResponseSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cidsThreatResponseSeverity.setDescription("The alarm severity as assigned by the Cisco Systems Threat Response engine.")
_CidsAlertEventRiskRating_Type = Unsigned32
_CidsAlertEventRiskRating_Object = MibScalar
cidsAlertEventRiskRating = _CidsAlertEventRiskRating_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 25),
    _CidsAlertEventRiskRating_Type()
)
cidsAlertEventRiskRating.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertEventRiskRating.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertEventRiskRating.setDescription("A risk factor that incorporates several additional pieces of information beyond the detection of a potentially malicious action. The factors that characterize this risk are the severity of the attack if it were to succeed, the fidelity of the signature, the relevance of the potential attack with respect to the target host, and the overall value of the target host to the customer.")
_CidsAlertIfIndex_Type = InterfaceIndex
_CidsAlertIfIndex_Object = MibScalar
cidsAlertIfIndex = _CidsAlertIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 26),
    _CidsAlertIfIndex_Type()
)
cidsAlertIfIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertIfIndex.setDescription("The ifIndex on which the activity was detected.")
_CidsAlertProtocol_Type = CiscoIpProtocol
_CidsAlertProtocol_Object = MibScalar
cidsAlertProtocol = _CidsAlertProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 27),
    _CidsAlertProtocol_Type()
)
cidsAlertProtocol.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertProtocol.setDescription("Identifies the IP protocol associated with the alert.")
_CidsAlertDeniedAttacker_Type = TruthValue
_CidsAlertDeniedAttacker_Object = MibScalar
cidsAlertDeniedAttacker = _CidsAlertDeniedAttacker_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 28),
    _CidsAlertDeniedAttacker_Type()
)
cidsAlertDeniedAttacker.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttacker.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttacker.setDescription("Indicates that the traffic from originating from the attacker is being blocked as a result of the alert. This element may be omitted if and only if its value is false.")
_CidsAlertDeniedFlow_Type = TruthValue
_CidsAlertDeniedFlow_Object = MibScalar
cidsAlertDeniedFlow = _CidsAlertDeniedFlow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 29),
    _CidsAlertDeniedFlow_Type()
)
cidsAlertDeniedFlow.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDeniedFlow.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDeniedFlow.setDescription("Indicates that the traffic on the TCP connection being blocked as a result of the alert. This element may be omitted if and only if its value is false.")
_CidsAlertDenyPacketReqNotPerf_Type = TruthValue
_CidsAlertDenyPacketReqNotPerf_Object = MibScalar
cidsAlertDenyPacketReqNotPerf = _CidsAlertDenyPacketReqNotPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 30),
    _CidsAlertDenyPacketReqNotPerf_Type()
)
cidsAlertDenyPacketReqNotPerf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyPacketReqNotPerf.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyPacketReqNotPerf.setDescription("Indicates whether the packet that triggered the alert would have been denied as a result of the alert if the intrusion prevention system was operating in inline mode. However, the packet was not actually denied because the intrusion prevention system was operating in promiscuous mode. This element may be omitted if and only if its value is false.")
_CidsAlertDenyFlowReqNotPerf_Type = TruthValue
_CidsAlertDenyFlowReqNotPerf_Object = MibScalar
cidsAlertDenyFlowReqNotPerf = _CidsAlertDenyFlowReqNotPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 31),
    _CidsAlertDenyFlowReqNotPerf_Type()
)
cidsAlertDenyFlowReqNotPerf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyFlowReqNotPerf.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyFlowReqNotPerf.setDescription("Indicates whether the flow that triggered the alert would have been denied as a result of the alert if the intrusion prevention system was operating in inline mode. However, this action was not actually taken because the intrusion prevention system was operating in promiscuous mode. This element may be omitted if and only if its value is false.")
_CidsAlertDenyAttackerReqNotPerf_Type = TruthValue
_CidsAlertDenyAttackerReqNotPerf_Object = MibScalar
cidsAlertDenyAttackerReqNotPerf = _CidsAlertDenyAttackerReqNotPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 32),
    _CidsAlertDenyAttackerReqNotPerf_Type()
)
cidsAlertDenyAttackerReqNotPerf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackerReqNotPerf.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackerReqNotPerf.setDescription("Indicates whether the traffic from the attacker that triggered the alert would have been denied as a result of the alert if the intrusion prevention system was operating in inline mode. However, this action was not actually taken because the intrusion prevention system was operating in promiscuous mode. This element may be omitted if and only if its value is false.")
_CidsAlertBlockConnectionReq_Type = TruthValue
_CidsAlertBlockConnectionReq_Object = MibScalar
cidsAlertBlockConnectionReq = _CidsAlertBlockConnectionReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 33),
    _CidsAlertBlockConnectionReq_Type()
)
cidsAlertBlockConnectionReq.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertBlockConnectionReq.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertBlockConnectionReq.setDescription("Indicates that a TCP connection has been requested to be blocked as a result of the alert. This element may be omitted if and only if its value is false.")
_CidsAlertLogAttackerPacketsAct_Type = TruthValue
_CidsAlertLogAttackerPacketsAct_Object = MibScalar
cidsAlertLogAttackerPacketsAct = _CidsAlertLogAttackerPacketsAct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 34),
    _CidsAlertLogAttackerPacketsAct_Type()
)
cidsAlertLogAttackerPacketsAct.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertLogAttackerPacketsAct.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertLogAttackerPacketsAct.setDescription("Indicates that packets associated with the attacker(s) identified by this alert are being logged. This element may be omitted if and only if its value is false.")
_CidsAlertLogVictimPacketsAct_Type = TruthValue
_CidsAlertLogVictimPacketsAct_Object = MibScalar
cidsAlertLogVictimPacketsAct = _CidsAlertLogVictimPacketsAct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 35),
    _CidsAlertLogVictimPacketsAct_Type()
)
cidsAlertLogVictimPacketsAct.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertLogVictimPacketsAct.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertLogVictimPacketsAct.setDescription("Indicates that packets associated with the victim(s) identified by this alert are being logged. This element may be omitted if and only if its value is false.")
_CidsAlertLogPairPacketsActivated_Type = TruthValue
_CidsAlertLogPairPacketsActivated_Object = MibScalar
cidsAlertLogPairPacketsActivated = _CidsAlertLogPairPacketsActivated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 36),
    _CidsAlertLogPairPacketsActivated_Type()
)
cidsAlertLogPairPacketsActivated.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertLogPairPacketsActivated.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertLogPairPacketsActivated.setDescription("Indicates that packets associated with the attacker/victim pair(s) identified by this alert are being logged. This element may be omitted if and only if its value is false.")
_CidsAlertRateLimitRequested_Type = TruthValue
_CidsAlertRateLimitRequested_Object = MibScalar
cidsAlertRateLimitRequested = _CidsAlertRateLimitRequested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 37),
    _CidsAlertRateLimitRequested_Type()
)
cidsAlertRateLimitRequested.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertRateLimitRequested.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertRateLimitRequested.setDescription("Indicates that traffic rate limiting based on the source address and protocol associated with the alert has been requested on external network devices. This element may be omitted if and only if its value is false.")
_CidsAlertDeniedAttackVictimPair_Type = TruthValue
_CidsAlertDeniedAttackVictimPair_Object = MibScalar
cidsAlertDeniedAttackVictimPair = _CidsAlertDeniedAttackVictimPair_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 38),
    _CidsAlertDeniedAttackVictimPair_Type()
)
cidsAlertDeniedAttackVictimPair.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttackVictimPair.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttackVictimPair.setDescription("Indicates that traffic from originating from the attackers address and destined for the victims address identified in the alert is being denied as a result of the alert. This element may be omitted if and only if its value is false.")
_CidsAlertDeniedAttackSericePair_Type = TruthValue
_CidsAlertDeniedAttackSericePair_Object = MibScalar
cidsAlertDeniedAttackSericePair = _CidsAlertDeniedAttackSericePair_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 39),
    _CidsAlertDeniedAttackSericePair_Type()
)
cidsAlertDeniedAttackSericePair.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttackSericePair.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDeniedAttackSericePair.setDescription("Indicates that traffic from originating from the attackers address and destined for the destination service port identified in the alert is being denied as a result of the alert. This element may be omitted if and only if its value is false.")
_CidsAlertDenyAttackVicReqNotPerf_Type = TruthValue
_CidsAlertDenyAttackVicReqNotPerf_Object = MibScalar
cidsAlertDenyAttackVicReqNotPerf = _CidsAlertDenyAttackVicReqNotPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 40),
    _CidsAlertDenyAttackVicReqNotPerf_Type()
)
cidsAlertDenyAttackVicReqNotPerf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackVicReqNotPerf.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackVicReqNotPerf.setDescription("Indicates that traffic from originating from the attackers address and destined for the victims address identified in the alert would have been denied as a result of the alert if the intrusion prevention system was operating in inline mode. However, this action was not actually taken because the intrusion prevention system was operating in promiscuous mode. This element may be omitted if and only if its value is false.")
_CidsAlertDenyAttackSerReqNotPerf_Type = TruthValue
_CidsAlertDenyAttackSerReqNotPerf_Object = MibScalar
cidsAlertDenyAttackSerReqNotPerf = _CidsAlertDenyAttackSerReqNotPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 41),
    _CidsAlertDenyAttackSerReqNotPerf_Type()
)
cidsAlertDenyAttackSerReqNotPerf.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackSerReqNotPerf.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyAttackSerReqNotPerf.setDescription("Indicates that traffic from originating from the attackers address and destined for the destination service port identified in the alert would have been denied as a result of the alert if the intrusion prevention system was operating in inline mode. However, this action was not actually taken because the intrusion prevention system was operating in promiscuous mode. This element may be omitted if and only if its value is false.")
_CidsAlertThreatValueRating_Type = Unsigned32
_CidsAlertThreatValueRating_Object = MibScalar
cidsAlertThreatValueRating = _CidsAlertThreatValueRating_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 42),
    _CidsAlertThreatValueRating_Type()
)
cidsAlertThreatValueRating.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertThreatValueRating.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertThreatValueRating.setDescription("Value that represents the calculated threat associated with the detected activity. The threat value consists of the cidsAlertEventRiskRating adjusted for the mitigation action performed. The threat value has a range between 0 and 100 (inclusive), where a value of 0 represents the lowest threat and 100 the greatest threat.")
_CidsAlertRiskRatingTargetValue_Type = CidsTargetValue
_CidsAlertRiskRatingTargetValue_Object = MibScalar
cidsAlertRiskRatingTargetValue = _CidsAlertRiskRatingTargetValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 43),
    _CidsAlertRiskRatingTargetValue_Type()
)
cidsAlertRiskRatingTargetValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingTargetValue.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingTargetValue.setDescription("Represents the asset value associated with a target identified in the alert.")
_CidsAlertRiskRatingRelevance_Type = CidsAttackRelevance
_CidsAlertRiskRatingRelevance_Object = MibScalar
cidsAlertRiskRatingRelevance = _CidsAlertRiskRatingRelevance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 44),
    _CidsAlertRiskRatingRelevance_Type()
)
cidsAlertRiskRatingRelevance.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingRelevance.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingRelevance.setDescription("Value that represents an attack's relevance to the destination target of this alert.")
_CidsAlertRiskRatingWatchList_Type = Unsigned32
_CidsAlertRiskRatingWatchList_Object = MibScalar
cidsAlertRiskRatingWatchList = _CidsAlertRiskRatingWatchList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 45),
    _CidsAlertRiskRatingWatchList_Type()
)
cidsAlertRiskRatingWatchList.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingWatchList.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertRiskRatingWatchList.setDescription("Value that represents the amount that the risk rating value was increased due to the source of the activity associated with the alert being on a watchlist.")
_CidsAlertDenyPacket_Type = TruthValue
_CidsAlertDenyPacket_Object = MibScalar
cidsAlertDenyPacket = _CidsAlertDenyPacket_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 46),
    _CidsAlertDenyPacket_Type()
)
cidsAlertDenyPacket.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertDenyPacket.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertDenyPacket.setDescription("This object indicates that the traffic originating from the attacker is being blocked as a result of the alert. This element may be omitted if and only if its value is 'false'.")
_CidsAlertBlockHost_Type = TruthValue
_CidsAlertBlockHost_Object = MibScalar
cidsAlertBlockHost = _CidsAlertBlockHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 47),
    _CidsAlertBlockHost_Type()
)
cidsAlertBlockHost.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertBlockHost.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertBlockHost.setDescription("This object indicates that a host has been requested to be blocked as a result of the alert. This element may be omitted if and only if its value is 'false'.")
_CidsAlertTcpOneWayResetSent_Type = TruthValue
_CidsAlertTcpOneWayResetSent_Object = MibScalar
cidsAlertTcpOneWayResetSent = _CidsAlertTcpOneWayResetSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 48),
    _CidsAlertTcpOneWayResetSent_Type()
)
cidsAlertTcpOneWayResetSent.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertTcpOneWayResetSent.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertTcpOneWayResetSent.setDescription("This object indicates an attempt to reset one side of the connection (the victim side). The victim address and ports affected must be implied from the information contained in the participant elements of the alert. This element may be omitted if and only if its value is 'false'.")


class _CidsAlertVirtualSensor_Type(SnmpAdminString):
    """Custom type cidsAlertVirtualSensor based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsAlertVirtualSensor_Type.__name__ = "SnmpAdminString"
_CidsAlertVirtualSensor_Object = MibScalar
cidsAlertVirtualSensor = _CidsAlertVirtualSensor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 2, 49),
    _CidsAlertVirtualSensor_Type()
)
cidsAlertVirtualSensor.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsAlertVirtualSensor.setStatus("current")
if mibBuilder.loadTexts:
    cidsAlertVirtualSensor.setDescription("This object represents the name of the virtual sensor associated with an Intrusion Prevention System alert. From the virtual sensor name one can correlate which signature set and configuration to look at to trouble shoot or tune the behavior of the sensor. The virtual sensor name with the signature ID should help in identifying the correct instance of the signature that fired the alert.")
_CidsError_ObjectIdentity = ObjectIdentity
cidsError = _CidsError_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 3)
)
_CidsErrorSeverity_Type = SnmpAdminString
_CidsErrorSeverity_Object = MibScalar
cidsErrorSeverity = _CidsErrorSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 3, 1),
    _CidsErrorSeverity_Type()
)
cidsErrorSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsErrorSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cidsErrorSeverity.setDescription("Severity of an error (warning, error or fatal for example). An example of a type of error that could occur would be when a requested action could not be completed because it would create a resource that would exceed a system resource limit.")
_CidsErrorName_Type = CidsErrorCode
_CidsErrorName_Object = MibScalar
cidsErrorName = _CidsErrorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 3, 2),
    _CidsErrorName_Type()
)
cidsErrorName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsErrorName.setStatus("current")
if mibBuilder.loadTexts:
    cidsErrorName.setDescription("An enumerated error code, which identifies a general class of errors.")
_CidsErrorMessage_Type = SnmpAdminString
_CidsErrorMessage_Object = MibScalar
cidsErrorMessage = _CidsErrorMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 3, 3),
    _CidsErrorMessage_Type()
)
cidsErrorMessage.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsErrorMessage.setStatus("current")
if mibBuilder.loadTexts:
    cidsErrorMessage.setDescription("A textual description of the error that occurred.")
_CidsHealth_ObjectIdentity = ObjectIdentity
cidsHealth = _CidsHealth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4)
)


class _CidsHealthPacketLoss_Type(Integer32):
    """Custom type cidsHealthPacketLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CidsHealthPacketLoss_Type.__name__ = "Integer32"
_CidsHealthPacketLoss_Object = MibScalar
cidsHealthPacketLoss = _CidsHealthPacketLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 1),
    _CidsHealthPacketLoss_Type()
)
cidsHealthPacketLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthPacketLoss.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthPacketLoss.setUnits("percent")
if mibBuilder.loadTexts:
    cidsHealthPacketLoss.setDescription("The percentage of packets lost at the device interface level.")


class _CidsHealthPacketDenialRate_Type(Integer32):
    """Custom type cidsHealthPacketDenialRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CidsHealthPacketDenialRate_Type.__name__ = "Integer32"
_CidsHealthPacketDenialRate_Object = MibScalar
cidsHealthPacketDenialRate = _CidsHealthPacketDenialRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 2),
    _CidsHealthPacketDenialRate_Type()
)
cidsHealthPacketDenialRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthPacketDenialRate.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthPacketDenialRate.setUnits("percent")
if mibBuilder.loadTexts:
    cidsHealthPacketDenialRate.setDescription("The percentage of packets denied due to protocol and security violations.")
_CidsHealthAlarmsGenerated_Type = Counter32
_CidsHealthAlarmsGenerated_Object = MibScalar
cidsHealthAlarmsGenerated = _CidsHealthAlarmsGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 3),
    _CidsHealthAlarmsGenerated_Type()
)
cidsHealthAlarmsGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthAlarmsGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthAlarmsGenerated.setDescription("The number of alarms generated, includes all currently defined alarm severities.")
_CidsHealthFragmentsInFRU_Type = Gauge32
_CidsHealthFragmentsInFRU_Object = MibScalar
cidsHealthFragmentsInFRU = _CidsHealthFragmentsInFRU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 4),
    _CidsHealthFragmentsInFRU_Type()
)
cidsHealthFragmentsInFRU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthFragmentsInFRU.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthFragmentsInFRU.setDescription("The number of fragments currently queued in the fragment reassembly unit.")
_CidsHealthDatagramsInFRU_Type = Gauge32
_CidsHealthDatagramsInFRU_Object = MibScalar
cidsHealthDatagramsInFRU = _CidsHealthDatagramsInFRU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 5),
    _CidsHealthDatagramsInFRU_Type()
)
cidsHealthDatagramsInFRU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthDatagramsInFRU.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthDatagramsInFRU.setDescription("The number of datagrams currently queued in the fragment reassembly unit.")
_CidsHealthTcpEmbryonicStreams_Type = Gauge32
_CidsHealthTcpEmbryonicStreams_Object = MibScalar
cidsHealthTcpEmbryonicStreams = _CidsHealthTcpEmbryonicStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 6),
    _CidsHealthTcpEmbryonicStreams_Type()
)
cidsHealthTcpEmbryonicStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthTcpEmbryonicStreams.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthTcpEmbryonicStreams.setDescription("The number of embryonic TCP streams currently queued in the device. TCP streams are considered embryonic if they have not completed the TCP three-way handshake.")
_CidsHealthTCPEstablishedStreams_Type = Gauge32
_CidsHealthTCPEstablishedStreams_Object = MibScalar
cidsHealthTCPEstablishedStreams = _CidsHealthTCPEstablishedStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 7),
    _CidsHealthTCPEstablishedStreams_Type()
)
cidsHealthTCPEstablishedStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthTCPEstablishedStreams.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthTCPEstablishedStreams.setDescription("The number of established TCP streams currently queued in the device. Once a stream has completed a TCP three-way handshake it will move to the established state.")
_CidsHealthTcpClosingStreams_Type = Gauge32
_CidsHealthTcpClosingStreams_Object = MibScalar
cidsHealthTcpClosingStreams = _CidsHealthTcpClosingStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 8),
    _CidsHealthTcpClosingStreams_Type()
)
cidsHealthTcpClosingStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthTcpClosingStreams.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthTcpClosingStreams.setDescription("The number of closing TCP streams currently queued in the device. A stream will move from the established state to closing when a valid FIN or RST flag is received.")
_CidsHealthTcpStreams_Type = Gauge32
_CidsHealthTcpStreams_Object = MibScalar
cidsHealthTcpStreams = _CidsHealthTcpStreams_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 9),
    _CidsHealthTcpStreams_Type()
)
cidsHealthTcpStreams.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthTcpStreams.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthTcpStreams.setDescription("The number of TCP streams (embryonic, established and closing) currently queued in the device.")
_CidsHealthActiveNodes_Type = Gauge32
_CidsHealthActiveNodes_Object = MibScalar
cidsHealthActiveNodes = _CidsHealthActiveNodes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 10),
    _CidsHealthActiveNodes_Type()
)
cidsHealthActiveNodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthActiveNodes.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthActiveNodes.setDescription("The number of active nodes currently queued in the device.")
_CidsHealthTcpDualIpAndPorts_Type = Gauge32
_CidsHealthTcpDualIpAndPorts_Object = MibScalar
cidsHealthTcpDualIpAndPorts = _CidsHealthTcpDualIpAndPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 11),
    _CidsHealthTcpDualIpAndPorts_Type()
)
cidsHealthTcpDualIpAndPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthTcpDualIpAndPorts.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthTcpDualIpAndPorts.setDescription("The number TCP nodes keyed on both IP addresses and both ports currently queued in the device.")
_CidsHealthUdpDualIpAndPorts_Type = Gauge32
_CidsHealthUdpDualIpAndPorts_Object = MibScalar
cidsHealthUdpDualIpAndPorts = _CidsHealthUdpDualIpAndPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 12),
    _CidsHealthUdpDualIpAndPorts_Type()
)
cidsHealthUdpDualIpAndPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthUdpDualIpAndPorts.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthUdpDualIpAndPorts.setDescription("The number UDP nodes keyed on both IP addresses and both ports currently queued in the device.")
_CidsHealthIpDualIp_Type = Gauge32
_CidsHealthIpDualIp_Object = MibScalar
cidsHealthIpDualIp = _CidsHealthIpDualIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 13),
    _CidsHealthIpDualIp_Type()
)
cidsHealthIpDualIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthIpDualIp.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthIpDualIp.setDescription("The number IP nodes keyed on both IP addresses currently queued in the device.")


class _CidsHealthIsSensorMemoryCritical_Type(Unsigned32):
    """Custom type cidsHealthIsSensorMemoryCritical based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CidsHealthIsSensorMemoryCritical_Type.__name__ = "Unsigned32"
_CidsHealthIsSensorMemoryCritical_Object = MibScalar
cidsHealthIsSensorMemoryCritical = _CidsHealthIsSensorMemoryCritical_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 14),
    _CidsHealthIsSensorMemoryCritical_Type()
)
cidsHealthIsSensorMemoryCritical.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthIsSensorMemoryCritical.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthIsSensorMemoryCritical.setDescription("A value between 0 and 10 that should rarely get above 3. If this is non-zero the sensor has stopped enforcing policy on some traffic in order to keep up with the current traffic load; the sensor is oversubscribed. The higher the number the more oversubscribed the sensor. It could be oversubscribed from a memory prospective and not traffic speed. For example on a 200 Mbit sensor this number might be 3 if the sensor was only seeing 100Mbit of traffic but 6000 connections per second which is over the rated capacity of the sensor. When the sensor is in Memory Critical state then a ciscoCidsError trap will be sent accordingly.")
_CidsHealthIsSensorActive_Type = TruthValue
_CidsHealthIsSensorActive_Object = MibScalar
cidsHealthIsSensorActive = _CidsHealthIsSensorActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 15),
    _CidsHealthIsSensorActive_Type()
)
cidsHealthIsSensorActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthIsSensorActive.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthIsSensorActive.setDescription("Indicates the failover status of the device. True indicates the device is currently active. False indicates it is in a standby mode.")
_CidsHealthCommandAndControlPort_Type = SnmpAdminString
_CidsHealthCommandAndControlPort_Object = MibScalar
cidsHealthCommandAndControlPort = _CidsHealthCommandAndControlPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 16),
    _CidsHealthCommandAndControlPort_Type()
)
cidsHealthCommandAndControlPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthCommandAndControlPort.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthCommandAndControlPort.setDescription("The status and network statistics of the currently configured Command and Control interface on the device. The Command and Control interface is where all of the communications for command and control of the sensor occurs. This is important to identify what interface a user will communicate with to control the sensor remotely and general health statistics for that interface.")
_CidsHealthSensorStatsResetTime_Type = TimeTicks
_CidsHealthSensorStatsResetTime_Object = MibScalar
cidsHealthSensorStatsResetTime = _CidsHealthSensorStatsResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 17),
    _CidsHealthSensorStatsResetTime_Type()
)
cidsHealthSensorStatsResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSensorStatsResetTime.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSensorStatsResetTime.setDescription("The value of SNMPv2-MIB::sysUpTime when the Sensor specific statistics was reset. The reset time is collectively for the following objects: cidsHealthPacketLoss, cidsHealthPacketDenies, cidsHealthAlarmsGenerated, cidsHealthFragmentsInFRU, cidsHealthDatagramsInFRU, cidsHealthTcpEmbryonicStreams, cidsHealthTcpEstablishedStreams, cidsHealthTcpClosingStreams, cidsHealthTcpStreams")
_CidsHealthSecMonAvailability_Type = TruthValue
_CidsHealthSecMonAvailability_Object = MibScalar
cidsHealthSecMonAvailability = _CidsHealthSecMonAvailability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 18),
    _CidsHealthSecMonAvailability_Type()
)
cidsHealthSecMonAvailability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonAvailability.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonAvailability.setDescription("This object indicates the availability of health and security monitor statistics. If the IPS health and security monitoring service is disabled, it will return false.")
_CidsHealthSecMonOverallHealth_Type = CidsHealthStatusColor
_CidsHealthSecMonOverallHealth_Object = MibScalar
cidsHealthSecMonOverallHealth = _CidsHealthSecMonOverallHealth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 19),
    _CidsHealthSecMonOverallHealth_Type()
)
cidsHealthSecMonOverallHealth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonOverallHealth.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonOverallHealth.setDescription("This object indicates IPS sensor's overall health value - green, yellow or red. The overall health status is set to the highest severity of all metrics that are configured to be applied to the IPS's health determination. For example, if the IPS is configured to use eight metrics to determine its health and seven of eight metrics are green while one of the metrics is red then the overall IPS health will be red. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonSoftwareVersion_Type(DisplayString):
    """Custom type cidsHealthSecMonSoftwareVersion based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CidsHealthSecMonSoftwareVersion_Type.__name__ = "DisplayString"
_CidsHealthSecMonSoftwareVersion_Object = MibScalar
cidsHealthSecMonSoftwareVersion = _CidsHealthSecMonSoftwareVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 20),
    _CidsHealthSecMonSoftwareVersion_Type()
)
cidsHealthSecMonSoftwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonSoftwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonSoftwareVersion.setDescription("This object indicates the IPS software version number (e.g., 6.2(1)E3). This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonSignatureVersion_Type(DisplayString):
    """Custom type cidsHealthSecMonSignatureVersion based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CidsHealthSecMonSignatureVersion_Type.__name__ = "DisplayString"
_CidsHealthSecMonSignatureVersion_Object = MibScalar
cidsHealthSecMonSignatureVersion = _CidsHealthSecMonSignatureVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 21),
    _CidsHealthSecMonSignatureVersion_Type()
)
cidsHealthSecMonSignatureVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonSignatureVersion.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonSignatureVersion.setDescription("This object indicates IPS signature version (e.g., 365.0). This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonLicenseStatus_Type(DisplayString):
    """Custom type cidsHealthSecMonLicenseStatus based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CidsHealthSecMonLicenseStatus_Type.__name__ = "DisplayString"
_CidsHealthSecMonLicenseStatus_Object = MibScalar
cidsHealthSecMonLicenseStatus = _CidsHealthSecMonLicenseStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 22),
    _CidsHealthSecMonLicenseStatus_Type()
)
cidsHealthSecMonLicenseStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonLicenseStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonLicenseStatus.setDescription("This object indicates IPS license status along with expiration date. For example it will contain the following possible values: - signatureUpdateKey: Not expired until: <timestamp> - trialKey: Not expired until: <timestamp> - expiredLicense - noLicense - invalidLicense - unknown The timestamp will be in the format: MM/DD/YYYY HH:MM:SS This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonOverallAppColor_Type = CidsHealthStatusColor
_CidsHealthSecMonOverallAppColor_Object = MibScalar
cidsHealthSecMonOverallAppColor = _CidsHealthSecMonOverallAppColor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 23),
    _CidsHealthSecMonOverallAppColor_Type()
)
cidsHealthSecMonOverallAppColor.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsHealthSecMonOverallAppColor.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonOverallAppColor.setDescription("This object indicates the aggregate health status of the applications - Main, Analysis Engine, Collaboration - where the status is equal to the most severe status of all three applications. It is used in both the heart beat and the metric change health traps.")
_CidsHealthSecMonMainAppStatus_Type = CidsApplicationStatus
_CidsHealthSecMonMainAppStatus_Object = MibScalar
cidsHealthSecMonMainAppStatus = _CidsHealthSecMonMainAppStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 24),
    _CidsHealthSecMonMainAppStatus_Type()
)
cidsHealthSecMonMainAppStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonMainAppStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonMainAppStatus.setDescription("This object indicates the running status for the control plane. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonAnalysisEngineStatus_Type = CidsApplicationStatus
_CidsHealthSecMonAnalysisEngineStatus_Object = MibScalar
cidsHealthSecMonAnalysisEngineStatus = _CidsHealthSecMonAnalysisEngineStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 25),
    _CidsHealthSecMonAnalysisEngineStatus_Type()
)
cidsHealthSecMonAnalysisEngineStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonAnalysisEngineStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonAnalysisEngineStatus.setDescription("This object indicates the running status for the Analysis Engine. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonCollaborationAppStatus_Type = CidsApplicationStatus
_CidsHealthSecMonCollaborationAppStatus_Object = MibScalar
cidsHealthSecMonCollaborationAppStatus = _CidsHealthSecMonCollaborationAppStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 26),
    _CidsHealthSecMonCollaborationAppStatus_Type()
)
cidsHealthSecMonCollaborationAppStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonCollaborationAppStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonCollaborationAppStatus.setDescription("This object indicates the running status for the Collaboration Application. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonByPassMode_Type = TruthValue
_CidsHealthSecMonByPassMode_Object = MibScalar
cidsHealthSecMonByPassMode = _CidsHealthSecMonByPassMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 27),
    _CidsHealthSecMonByPassMode_Type()
)
cidsHealthSecMonByPassMode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsHealthSecMonByPassMode.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonByPassMode.setDescription("This object indicates the bypass mode. A value of 'true' indicates bypass mode is on and a value of 'false' indicates it is off. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonMissedPktPctAndThresh_Type(DisplayString):
    """Custom type cidsHealthSecMonMissedPktPctAndThresh based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CidsHealthSecMonMissedPktPctAndThresh_Type.__name__ = "DisplayString"
_CidsHealthSecMonMissedPktPctAndThresh_Object = MibScalar
cidsHealthSecMonMissedPktPctAndThresh = _CidsHealthSecMonMissedPktPctAndThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 28),
    _CidsHealthSecMonMissedPktPctAndThresh_Type()
)
cidsHealthSecMonMissedPktPctAndThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonMissedPktPctAndThresh.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonMissedPktPctAndThresh.setDescription("This object indicates the missed packet percentage and missed packets percentage threshold aggregated for all interfaces. For example, 'missedPacketPercentage=1 redThreshold=6 yellowThreshold=1'. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonAnalysisEngMemPercent_Type(Integer32):
    """Custom type cidsHealthSecMonAnalysisEngMemPercent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CidsHealthSecMonAnalysisEngMemPercent_Type.__name__ = "Integer32"
_CidsHealthSecMonAnalysisEngMemPercent_Object = MibScalar
cidsHealthSecMonAnalysisEngMemPercent = _CidsHealthSecMonAnalysisEngMemPercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 29),
    _CidsHealthSecMonAnalysisEngMemPercent_Type()
)
cidsHealthSecMonAnalysisEngMemPercent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonAnalysisEngMemPercent.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonAnalysisEngMemPercent.setUnits("percent")
if mibBuilder.loadTexts:
    cidsHealthSecMonAnalysisEngMemPercent.setDescription("This object indicates the percentage of memory used by Analysis Engine. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")


class _CidsHealthSecMonSensorLoad_Type(Integer32):
    """Custom type cidsHealthSecMonSensorLoad based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CidsHealthSecMonSensorLoad_Type.__name__ = "Integer32"
_CidsHealthSecMonSensorLoad_Object = MibScalar
cidsHealthSecMonSensorLoad = _CidsHealthSecMonSensorLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 30),
    _CidsHealthSecMonSensorLoad_Type()
)
cidsHealthSecMonSensorLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonSensorLoad.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonSensorLoad.setDescription("This object indicates sensor inspection load. This object is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonSensorLoadColor_Type = CidsHealthStatusColor
_CidsHealthSecMonSensorLoadColor_Object = MibScalar
cidsHealthSecMonSensorLoadColor = _CidsHealthSecMonSensorLoadColor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 31),
    _CidsHealthSecMonSensorLoadColor_Type()
)
cidsHealthSecMonSensorLoadColor.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cidsHealthSecMonSensorLoadColor.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonSensorLoadColor.setDescription("This object indicates the status of current sensor load, indicated using status colors. The color is determined based on the sensor load percentage and configured threshold value.")
_CidsHealthSecMonVirtSensorStatusTable_Object = MibTable
cidsHealthSecMonVirtSensorStatusTable = _CidsHealthSecMonVirtSensorStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 32)
)
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatusTable.setDescription("This table contains the status of each virtual sensor. There will be one entry per virtual sensor in the system. This is the status of the network that the virtual sensor is monitoring. A virtual sensor can be added either through the configuration CLI or through a management application such as IME/CSM; once it is added to the system it will appear in this table. If a virtual sensor is removed from the system through one of the management interfaces it will no longer appear in this table. This table is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonVirtSensorStatusEntry_Object = MibTableRow
cidsHealthSecMonVirtSensorStatusEntry = _CidsHealthSecMonVirtSensorStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 32, 1)
)
cidsHealthSecMonVirtSensorStatusEntry.setIndexNames(
    (0, "CISCO-CIDS-MIB", "cidsHealthSecMonVirtSensorName"),
)
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatusEntry.setDescription("An entry (conceptual row) in the cidsHealthSecMonVirtSensorStatusTable. There will be one per virtual sensor on the system. A virtual sensor allows one to logically separate their sensor configuration for different sets of interfaces. For example virtual sensor vs0 may apply to one set of interfaces and vs1 would apply to another set of interfaces. This table allows someone to get the status of each of the virtual sensors to determine the health of the associated networks. For example you could have vs0 monitoring your finance networks and vs1 monitoring your engineering networks and track the health of each of these networks independently.")


class _CidsHealthSecMonVirtSensorName_Type(DisplayString):
    """Custom type cidsHealthSecMonVirtSensorName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsHealthSecMonVirtSensorName_Type.__name__ = "DisplayString"
_CidsHealthSecMonVirtSensorName_Object = MibTableColumn
cidsHealthSecMonVirtSensorName = _CidsHealthSecMonVirtSensorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 32, 1, 1),
    _CidsHealthSecMonVirtSensorName_Type()
)
cidsHealthSecMonVirtSensorName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorName.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorName.setDescription("This object represents the name of the virtual sensor. Through the IPS configuration the sensor name can be correlated with the sensor configuration and the associated interfaces to identify which networks are having good or bad health status. The reason there are multiple virtual sensor configurations is to allow different configurations for different sets of network interfaces.")
_CidsHealthSecMonVirtSensorStatus_Type = CidsHealthStatusColor
_CidsHealthSecMonVirtSensorStatus_Object = MibTableColumn
cidsHealthSecMonVirtSensorStatus = _CidsHealthSecMonVirtSensorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 32, 1, 2),
    _CidsHealthSecMonVirtSensorStatus_Type()
)
cidsHealthSecMonVirtSensorStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatus.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonVirtSensorStatus.setDescription("This object represents the virtual sensor network status level. From the color rating associated with the virtual sensor you can determine the overall health of the attached networks. If the color is green everything is fine, the IPS is not indicating a problem. If the color is yellow you should check as there maybe issues occuring on the attached network. If the status is red the network needs attention as problems are detected and network security is critical.")
_CidsHealthSecMonDataStorageTable_Object = MibTable
cidsHealthSecMonDataStorageTable = _CidsHealthSecMonDataStorageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 33)
)
if mibBuilder.loadTexts:
    cidsHealthSecMonDataStorageTable.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonDataStorageTable.setDescription("This is the table of disk partition details: Partition Name Total Space In Partition Utilized Space This table tells how each of the file systems are utilized on the IPS. If the file systems approach 100% utilization that may indicate a problem. This table should remain fixed size unless an upgrade/install changes the partition count. The user does not have control over the number of partitions or the ability to add and remove partitions. This table is instantiated only if the value of cidsHealthSecMonAvailability is set to 'true'.")
_CidsHealthSecMonDataStorageEntry_Object = MibTableRow
cidsHealthSecMonDataStorageEntry = _CidsHealthSecMonDataStorageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 33, 1)
)
cidsHealthSecMonDataStorageEntry.setIndexNames(
    (0, "CISCO-CIDS-MIB", "cidsHealthSecMonPartitionName"),
)
if mibBuilder.loadTexts:
    cidsHealthSecMonDataStorageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonDataStorageEntry.setDescription("An entry (conceptual row) in the cidsHealthSecMonDataStorageTable. There will be one row per partition. This table is here to track the health of the storage on the IPS sensor. The following partitions will have their status displayed as part of the data storage table: system This is the root file system on the sensor; this file system should not change too much over time and should not be full. application-data This is the main file system where application binaries, application logs and configuration data is stored. This file system will change due to logging and configuration changes; if this file system is full it will present stability problems. This partition is the most important in the system to monitor. boot Kernel/boot data storage partition; this should not change much other than during an image upgrade. application-log This partition has fixed sized files to store IPLOG data. This will likely run near full capacity without being a problem. The most important partition to monitor over time is the application-data partition; if it runs to capacity problems will occur as processes will no longer be able to write data to the file system. Note: File system setup and utilization will vary per platform model; there are no perfect rules for monitoring these across all platforms however you should be able to use trends over time to indicate if you are going to fill up a file system that should not run at capacity such as the application-data partition.")


class _CidsHealthSecMonPartitionName_Type(DisplayString):
    """Custom type cidsHealthSecMonPartitionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CidsHealthSecMonPartitionName_Type.__name__ = "DisplayString"
_CidsHealthSecMonPartitionName_Object = MibTableColumn
cidsHealthSecMonPartitionName = _CidsHealthSecMonPartitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 33, 1, 1),
    _CidsHealthSecMonPartitionName_Type()
)
cidsHealthSecMonPartitionName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cidsHealthSecMonPartitionName.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonPartitionName.setDescription("Name of the disk partition. For example: system application-data boot application-log")
_CidsHealthSecMonTotalPartitionSpace_Type = Unsigned32
_CidsHealthSecMonTotalPartitionSpace_Object = MibTableColumn
cidsHealthSecMonTotalPartitionSpace = _CidsHealthSecMonTotalPartitionSpace_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 33, 1, 2),
    _CidsHealthSecMonTotalPartitionSpace_Type()
)
cidsHealthSecMonTotalPartitionSpace.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonTotalPartitionSpace.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonTotalPartitionSpace.setUnits("MB")
if mibBuilder.loadTexts:
    cidsHealthSecMonTotalPartitionSpace.setDescription("This object represents the total disk space on the partition in megabytes.")
_CidsHealthSecMonUtilizedPartitionSpace_Type = Unsigned32
_CidsHealthSecMonUtilizedPartitionSpace_Object = MibTableColumn
cidsHealthSecMonUtilizedPartitionSpace = _CidsHealthSecMonUtilizedPartitionSpace_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 1, 4, 33, 1, 3),
    _CidsHealthSecMonUtilizedPartitionSpace_Type()
)
cidsHealthSecMonUtilizedPartitionSpace.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cidsHealthSecMonUtilizedPartitionSpace.setStatus("current")
if mibBuilder.loadTexts:
    cidsHealthSecMonUtilizedPartitionSpace.setUnits("MB")
if mibBuilder.loadTexts:
    cidsHealthSecMonUtilizedPartitionSpace.setDescription("This object represents the total amount of utilized disk space in megabytes.")
_CiscoCidsMIBConform_ObjectIdentity = ObjectIdentity
ciscoCidsMIBConform = _CiscoCidsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2)
)
_CiscoCidsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCidsMIBCompliances = _CiscoCidsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1)
)
_CiscoCidsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCidsMIBGroups = _CiscoCidsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2)
)

# Managed Objects groups

ciscoCidsGeneralObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 1)
)
ciscoCidsGeneralObjectGroup.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppName"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppId"),
        ("CISCO-CIDS-MIB", "cidsNotificationsEnabled"))
)
if mibBuilder.loadTexts:
    ciscoCidsGeneralObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCidsGeneralObjectGroup.setDescription("General Objects.")

ciscoCidsAlertObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 2)
)
ciscoCidsAlertObjectGroup.setObjects(
      *(("CISCO-CIDS-MIB", "cidsAlertSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertAlarmTraits"),
        ("CISCO-CIDS-MIB", "cidsAlertSignature"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigName"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSubSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureVersion"),
        ("CISCO-CIDS-MIB", "cidsAlertSummary"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryType"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryFinal"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryInitialAlert"),
        ("CISCO-CIDS-MIB", "cidsAlertInterfaceGroup"),
        ("CISCO-CIDS-MIB", "cidsAlertVlan"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimContext"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerContext"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimAddress"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerAddress"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLoggingActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertTcpResetSent"),
        ("CISCO-CIDS-MIB", "cidsAlertShunRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDetails"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLogId"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseStatus"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertEventRiskRating"))
)
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroup.setDescription("Alert Objects.")

ciscoCidsErrorObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 3)
)
ciscoCidsErrorObjectGroup.setObjects(
      *(("CISCO-CIDS-MIB", "cidsErrorSeverity"),
        ("CISCO-CIDS-MIB", "cidsErrorName"),
        ("CISCO-CIDS-MIB", "cidsErrorMessage"))
)
if mibBuilder.loadTexts:
    ciscoCidsErrorObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsErrorObjectGroup.setDescription("Error Objects.")

ciscoCidsHealthObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 5)
)
ciscoCidsHealthObjectGroup.setObjects(
      *(("CISCO-CIDS-MIB", "cidsHealthPacketLoss"),
        ("CISCO-CIDS-MIB", "cidsHealthPacketDenialRate"),
        ("CISCO-CIDS-MIB", "cidsHealthAlarmsGenerated"),
        ("CISCO-CIDS-MIB", "cidsHealthFragmentsInFRU"),
        ("CISCO-CIDS-MIB", "cidsHealthDatagramsInFRU"),
        ("CISCO-CIDS-MIB", "cidsHealthTcpEmbryonicStreams"),
        ("CISCO-CIDS-MIB", "cidsHealthTCPEstablishedStreams"),
        ("CISCO-CIDS-MIB", "cidsHealthTcpClosingStreams"),
        ("CISCO-CIDS-MIB", "cidsHealthTcpStreams"),
        ("CISCO-CIDS-MIB", "cidsHealthActiveNodes"),
        ("CISCO-CIDS-MIB", "cidsHealthTcpDualIpAndPorts"),
        ("CISCO-CIDS-MIB", "cidsHealthUdpDualIpAndPorts"),
        ("CISCO-CIDS-MIB", "cidsHealthIpDualIp"),
        ("CISCO-CIDS-MIB", "cidsHealthIsSensorMemoryCritical"),
        ("CISCO-CIDS-MIB", "cidsHealthIsSensorActive"),
        ("CISCO-CIDS-MIB", "cidsHealthCommandAndControlPort"),
        ("CISCO-CIDS-MIB", "cidsHealthSensorStatsResetTime"))
)
if mibBuilder.loadTexts:
    ciscoCidsHealthObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsHealthObjectGroup.setDescription("Health Objects.")

ciscoCidsGeneralObjectGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 6)
)
ciscoCidsGeneralObjectGroupRev1.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsNotificationsEnabled"))
)
if mibBuilder.loadTexts:
    ciscoCidsGeneralObjectGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsGeneralObjectGroupRev1.setDescription("General Objects.")

ciscoCidsAlertObjectGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 7)
)
ciscoCidsAlertObjectGroupRev1.setObjects(
      *(("CISCO-CIDS-MIB", "cidsAlertSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertAlarmTraits"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigName"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSubSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimAddress"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerAddress"))
)
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroupRev1.setDescription("Alert Objects.")

ciscoCidsOptionalObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 8)
)
ciscoCidsOptionalObjectGroup.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppName"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignature"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureVersion"),
        ("CISCO-CIDS-MIB", "cidsAlertSummary"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryType"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryFinal"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryInitialAlert"),
        ("CISCO-CIDS-MIB", "cidsAlertInterfaceGroup"),
        ("CISCO-CIDS-MIB", "cidsAlertVlan"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimContext"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerContext"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLoggingActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertTcpResetSent"),
        ("CISCO-CIDS-MIB", "cidsAlertShunRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDetails"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLogId"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseStatus"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertEventRiskRating"),
        ("CISCO-CIDS-MIB", "cidsAlertIfIndex"),
        ("CISCO-CIDS-MIB", "cidsAlertProtocol"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttacker"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedFlow"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyPacketReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyFlowReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackerReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertBlockConnectionReq"),
        ("CISCO-CIDS-MIB", "cidsAlertLogAttackerPacketsAct"),
        ("CISCO-CIDS-MIB", "cidsAlertLogVictimPacketsAct"),
        ("CISCO-CIDS-MIB", "cidsAlertLogPairPacketsActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertRateLimitRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttackVictimPair"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttackSericePair"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackVicReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackSerReqNotPerf"))
)
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroup.setDescription("Optional Objects.")

ciscoCidsOptionalObjectGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 9)
)
ciscoCidsOptionalObjectGroupRev1.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppName"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorAppId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignature"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureVersion"),
        ("CISCO-CIDS-MIB", "cidsAlertSummary"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryType"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryFinal"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryInitialAlert"),
        ("CISCO-CIDS-MIB", "cidsAlertInterfaceGroup"),
        ("CISCO-CIDS-MIB", "cidsAlertVlan"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimContext"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerContext"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLoggingActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertTcpResetSent"),
        ("CISCO-CIDS-MIB", "cidsAlertShunRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDetails"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLogId"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseStatus"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertEventRiskRating"),
        ("CISCO-CIDS-MIB", "cidsAlertIfIndex"),
        ("CISCO-CIDS-MIB", "cidsAlertProtocol"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttacker"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedFlow"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyPacketReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyFlowReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackerReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertBlockConnectionReq"),
        ("CISCO-CIDS-MIB", "cidsAlertLogAttackerPacketsAct"),
        ("CISCO-CIDS-MIB", "cidsAlertLogVictimPacketsAct"),
        ("CISCO-CIDS-MIB", "cidsAlertLogPairPacketsActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertRateLimitRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttackVictimPair"),
        ("CISCO-CIDS-MIB", "cidsAlertDeniedAttackSericePair"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackVicReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertDenyAttackSerReqNotPerf"),
        ("CISCO-CIDS-MIB", "cidsAlertThreatValueRating"),
        ("CISCO-CIDS-MIB", "cidsAlertRiskRatingTargetValue"),
        ("CISCO-CIDS-MIB", "cidsAlertRiskRatingRelevance"),
        ("CISCO-CIDS-MIB", "cidsAlertRiskRatingWatchList"))
)
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev1.setDescription("Optional Objects.")

ciscoCidsOptionalObjectGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 10)
)
ciscoCidsOptionalObjectGroupRev2.setObjects(
      *(("CISCO-CIDS-MIB", "cidsAlertDenyPacket"),
        ("CISCO-CIDS-MIB", "cidsAlertBlockHost"),
        ("CISCO-CIDS-MIB", "cidsAlertTcpOneWayResetSent"))
)
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev2.setDescription("A collection of optional objects which provide sensor events and alerts information.")

ciscoCidsAlertObjectGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 11)
)
ciscoCidsAlertObjectGroupRev2.setObjects(
      *(("CISCO-CIDS-MIB", "cidsAlertSignature"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureVersion"),
        ("CISCO-CIDS-MIB", "cidsAlertSummary"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryType"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryFinal"),
        ("CISCO-CIDS-MIB", "cidsAlertSummaryInitialAlert"),
        ("CISCO-CIDS-MIB", "cidsAlertVlan"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimContext"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerContext"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLoggingActivated"),
        ("CISCO-CIDS-MIB", "cidsAlertTcpResetSent"),
        ("CISCO-CIDS-MIB", "cidsAlertShunRequested"),
        ("CISCO-CIDS-MIB", "cidsAlertDetails"),
        ("CISCO-CIDS-MIB", "cidsAlertIpLogId"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseStatus"),
        ("CISCO-CIDS-MIB", "cidsThreatResponseSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertEventRiskRating"))
)
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsAlertObjectGroupRev2.setDescription("A collection of objects that provide sensor alert information.")

ciscoCidsHealthObjectGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 12)
)
ciscoCidsHealthObjectGroupRev1.setObjects(
      *(("CISCO-CIDS-MIB", "cidsHealthSecMonAvailability"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallHealth"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSoftwareVersion"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSignatureVersion"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonLicenseStatus"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonMainAppStatus"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonAnalysisEngineStatus"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonByPassMode"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonMissedPktPctAndThresh"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonAnalysisEngMemPercent"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSensorLoad"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonVirtSensorStatus"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonCollaborationAppStatus"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonTotalPartitionSpace"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonUtilizedPartitionSpace"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallAppColor"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSensorLoadColor"))
)
if mibBuilder.loadTexts:
    ciscoCidsHealthObjectGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsHealthObjectGroupRev1.setDescription("A collection of objects that provide sensor health status.")

ciscoCidsOptionalObjectGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 13)
)
ciscoCidsOptionalObjectGroupRev3.setObjects(
    ("CISCO-CIDS-MIB", "cidsAlertVirtualSensor")
)
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCidsOptionalObjectGroupRev3.setDescription("A collection of optional objects which provide sensor events and alerts information.")


# Notification objects

ciscoCidsAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 0, 1)
)
ciscoCidsAlert.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsAlertSeverity"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigName"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertSignatureSubSigId"),
        ("CISCO-CIDS-MIB", "cidsAlertAlarmTraits"),
        ("CISCO-CIDS-MIB", "cidsAlertAttackerAddress"),
        ("CISCO-CIDS-MIB", "cidsAlertVictimAddress"))
)
if mibBuilder.loadTexts:
    ciscoCidsAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsAlert.setDescription("Event indicating that some suspicious or malicious activity has been detected on a monitored network.")

ciscoCidsError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 0, 2)
)
ciscoCidsError.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsErrorSeverity"),
        ("CISCO-CIDS-MIB", "cidsErrorName"),
        ("CISCO-CIDS-MIB", "cidsErrorMessage"))
)
if mibBuilder.loadTexts:
    ciscoCidsError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsError.setDescription("Event indicating that an error has occurred.")

ciscoCidsHealthHeartBeat = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 0, 3)
)
ciscoCidsHealthHeartBeat.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallAppColor"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSensorLoadColor"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallHealth"))
)
if mibBuilder.loadTexts:
    ciscoCidsHealthHeartBeat.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsHealthHeartBeat.setDescription("This notification is triggered by the heart beat events (evStatus). The heartbeat is configured to run on a periodic basis and can be enabled/disabled through heart beat configuration under the health service. If the heart beat is disabled these notification events will not be sent. This notification is supposed to mirror the heart beat evStatus message however it is a subset of the most critical pieces of data. Namely this will include the following pieces of data: - Event ID - Host ID - Local Time - UTC Time - Overall Application Color - Sensor/Inspection Load Color - Overall Health")

ciscoCidsHealthMetricChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 0, 4)
)
ciscoCidsHealthMetricChange.setObjects(
      *(("CISCO-CIDS-MIB", "cidsGeneralEventId"),
        ("CISCO-CIDS-MIB", "cidsGeneralOriginatorHostId"),
        ("CISCO-CIDS-MIB", "cidsGeneralLocalTime"),
        ("CISCO-CIDS-MIB", "cidsGeneralUTCTime"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallAppColor"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonSensorLoadColor"),
        ("CISCO-CIDS-MIB", "cidsHealthSecMonOverallHealth"))
)
if mibBuilder.loadTexts:
    ciscoCidsHealthMetricChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsHealthMetricChange.setDescription("This notification notifies the recipient of health and security status changes. This notification is triggered when there is a change in the value of monitored metrics as indicated by evStatus message. This notification will include the following important subset of attributes from evStatus message: - Event ID - Host ID - Local Time - UTC Time - Overall Application Color - Sensor/Inspection Load Color - Overall Health This is similar to the heart beat, however the triggering condition is different. The heart beat fires on a regular interval and this is sent immediately after a change in a monitored metric. Metric change notifications can be enabled while the heart beat is disabled.")


# Notifications groups

ciscoCidsNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 4)
)
ciscoCidsNotificationsGroup.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsAlert"),
        ("CISCO-CIDS-MIB", "ciscoCidsError"))
)
if mibBuilder.loadTexts:
    ciscoCidsNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsNotificationsGroup.setDescription("The notifications which are required.")

ciscoCidsNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 2, 14)
)
ciscoCidsNotificationsGroupRev1.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsHealthHeartBeat"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthMetricChange"))
)
if mibBuilder.loadTexts:
    ciscoCidsNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsNotificationsGroupRev1.setDescription("A collection of objects that provide sensor health and metric change related trap information.")


# Agent capabilities


# Module compliance

ciscoCidsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1, 1)
)
ciscoCidsMIBCompliance.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsGeneralObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsErrorObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoCidsMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCidsMIBCompliance.setDescription("The compliance statement for entities which implement the Cids MIB")

ciscoCidsMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1, 2)
)
ciscoCidsMIBComplianceRev1.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsGeneralObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsErrorObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsNotificationsGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cids MIB")

ciscoCidsMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1, 3)
)
ciscoCidsMIBComplianceRev2.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsGeneralObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsErrorObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsNotificationsGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cids MIB")

ciscoCidsMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1, 4)
)
ciscoCidsMIBComplianceRev3.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsGeneralObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsErrorObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsNotificationsGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev2"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cids MIB")

ciscoCidsMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 383, 2, 1, 5)
)
ciscoCidsMIBComplianceRev4.setObjects(
      *(("CISCO-CIDS-MIB", "ciscoCidsErrorObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsGeneralObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroupRev2"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsNotificationsGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsHealthObjectGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsNotificationsGroup"),
        ("CISCO-CIDS-MIB", "ciscoCidsAlertObjectGroupRev1"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev3"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev2"),
        ("CISCO-CIDS-MIB", "ciscoCidsOptionalObjectGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCidsMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cids MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CIDS-MIB",
    **{"CidsHealthStatusColor": CidsHealthStatusColor,
       "CidsApplicationStatus": CidsApplicationStatus,
       "CidsErrorCode": CidsErrorCode,
       "CidsTargetValue": CidsTargetValue,
       "CidsAttackRelevance": CidsAttackRelevance,
       "ciscoCidsMIB": ciscoCidsMIB,
       "ciscoCidsMIBNotifs": ciscoCidsMIBNotifs,
       "ciscoCidsAlert": ciscoCidsAlert,
       "ciscoCidsError": ciscoCidsError,
       "ciscoCidsHealthHeartBeat": ciscoCidsHealthHeartBeat,
       "ciscoCidsHealthMetricChange": ciscoCidsHealthMetricChange,
       "ciscoCidsMIBObjects": ciscoCidsMIBObjects,
       "cidsGeneral": cidsGeneral,
       "cidsGeneralEventId": cidsGeneralEventId,
       "cidsGeneralLocalTime": cidsGeneralLocalTime,
       "cidsGeneralUTCTime": cidsGeneralUTCTime,
       "cidsGeneralOriginatorHostId": cidsGeneralOriginatorHostId,
       "cidsGeneralOriginatorAppName": cidsGeneralOriginatorAppName,
       "cidsGeneralOriginatorAppId": cidsGeneralOriginatorAppId,
       "cidsNotificationsEnabled": cidsNotificationsEnabled,
       "cidsAlert": cidsAlert,
       "cidsAlertSeverity": cidsAlertSeverity,
       "cidsAlertAlarmTraits": cidsAlertAlarmTraits,
       "cidsAlertSignature": cidsAlertSignature,
       "cidsAlertSignatureSigName": cidsAlertSignatureSigName,
       "cidsAlertSignatureSigId": cidsAlertSignatureSigId,
       "cidsAlertSignatureSubSigId": cidsAlertSignatureSubSigId,
       "cidsAlertSignatureVersion": cidsAlertSignatureVersion,
       "cidsAlertSummary": cidsAlertSummary,
       "cidsAlertSummaryType": cidsAlertSummaryType,
       "cidsAlertSummaryFinal": cidsAlertSummaryFinal,
       "cidsAlertSummaryInitialAlert": cidsAlertSummaryInitialAlert,
       "cidsAlertInterfaceGroup": cidsAlertInterfaceGroup,
       "cidsAlertVlan": cidsAlertVlan,
       "cidsAlertVictimContext": cidsAlertVictimContext,
       "cidsAlertAttackerContext": cidsAlertAttackerContext,
       "cidsAlertAttackerAddress": cidsAlertAttackerAddress,
       "cidsAlertVictimAddress": cidsAlertVictimAddress,
       "cidsAlertIpLoggingActivated": cidsAlertIpLoggingActivated,
       "cidsAlertTcpResetSent": cidsAlertTcpResetSent,
       "cidsAlertShunRequested": cidsAlertShunRequested,
       "cidsAlertDetails": cidsAlertDetails,
       "cidsAlertIpLogId": cidsAlertIpLogId,
       "cidsThreatResponseStatus": cidsThreatResponseStatus,
       "cidsThreatResponseSeverity": cidsThreatResponseSeverity,
       "cidsAlertEventRiskRating": cidsAlertEventRiskRating,
       "cidsAlertIfIndex": cidsAlertIfIndex,
       "cidsAlertProtocol": cidsAlertProtocol,
       "cidsAlertDeniedAttacker": cidsAlertDeniedAttacker,
       "cidsAlertDeniedFlow": cidsAlertDeniedFlow,
       "cidsAlertDenyPacketReqNotPerf": cidsAlertDenyPacketReqNotPerf,
       "cidsAlertDenyFlowReqNotPerf": cidsAlertDenyFlowReqNotPerf,
       "cidsAlertDenyAttackerReqNotPerf": cidsAlertDenyAttackerReqNotPerf,
       "cidsAlertBlockConnectionReq": cidsAlertBlockConnectionReq,
       "cidsAlertLogAttackerPacketsAct": cidsAlertLogAttackerPacketsAct,
       "cidsAlertLogVictimPacketsAct": cidsAlertLogVictimPacketsAct,
       "cidsAlertLogPairPacketsActivated": cidsAlertLogPairPacketsActivated,
       "cidsAlertRateLimitRequested": cidsAlertRateLimitRequested,
       "cidsAlertDeniedAttackVictimPair": cidsAlertDeniedAttackVictimPair,
       "cidsAlertDeniedAttackSericePair": cidsAlertDeniedAttackSericePair,
       "cidsAlertDenyAttackVicReqNotPerf": cidsAlertDenyAttackVicReqNotPerf,
       "cidsAlertDenyAttackSerReqNotPerf": cidsAlertDenyAttackSerReqNotPerf,
       "cidsAlertThreatValueRating": cidsAlertThreatValueRating,
       "cidsAlertRiskRatingTargetValue": cidsAlertRiskRatingTargetValue,
       "cidsAlertRiskRatingRelevance": cidsAlertRiskRatingRelevance,
       "cidsAlertRiskRatingWatchList": cidsAlertRiskRatingWatchList,
       "cidsAlertDenyPacket": cidsAlertDenyPacket,
       "cidsAlertBlockHost": cidsAlertBlockHost,
       "cidsAlertTcpOneWayResetSent": cidsAlertTcpOneWayResetSent,
       "cidsAlertVirtualSensor": cidsAlertVirtualSensor,
       "cidsError": cidsError,
       "cidsErrorSeverity": cidsErrorSeverity,
       "cidsErrorName": cidsErrorName,
       "cidsErrorMessage": cidsErrorMessage,
       "cidsHealth": cidsHealth,
       "cidsHealthPacketLoss": cidsHealthPacketLoss,
       "cidsHealthPacketDenialRate": cidsHealthPacketDenialRate,
       "cidsHealthAlarmsGenerated": cidsHealthAlarmsGenerated,
       "cidsHealthFragmentsInFRU": cidsHealthFragmentsInFRU,
       "cidsHealthDatagramsInFRU": cidsHealthDatagramsInFRU,
       "cidsHealthTcpEmbryonicStreams": cidsHealthTcpEmbryonicStreams,
       "cidsHealthTCPEstablishedStreams": cidsHealthTCPEstablishedStreams,
       "cidsHealthTcpClosingStreams": cidsHealthTcpClosingStreams,
       "cidsHealthTcpStreams": cidsHealthTcpStreams,
       "cidsHealthActiveNodes": cidsHealthActiveNodes,
       "cidsHealthTcpDualIpAndPorts": cidsHealthTcpDualIpAndPorts,
       "cidsHealthUdpDualIpAndPorts": cidsHealthUdpDualIpAndPorts,
       "cidsHealthIpDualIp": cidsHealthIpDualIp,
       "cidsHealthIsSensorMemoryCritical": cidsHealthIsSensorMemoryCritical,
       "cidsHealthIsSensorActive": cidsHealthIsSensorActive,
       "cidsHealthCommandAndControlPort": cidsHealthCommandAndControlPort,
       "cidsHealthSensorStatsResetTime": cidsHealthSensorStatsResetTime,
       "cidsHealthSecMonAvailability": cidsHealthSecMonAvailability,
       "cidsHealthSecMonOverallHealth": cidsHealthSecMonOverallHealth,
       "cidsHealthSecMonSoftwareVersion": cidsHealthSecMonSoftwareVersion,
       "cidsHealthSecMonSignatureVersion": cidsHealthSecMonSignatureVersion,
       "cidsHealthSecMonLicenseStatus": cidsHealthSecMonLicenseStatus,
       "cidsHealthSecMonOverallAppColor": cidsHealthSecMonOverallAppColor,
       "cidsHealthSecMonMainAppStatus": cidsHealthSecMonMainAppStatus,
       "cidsHealthSecMonAnalysisEngineStatus": cidsHealthSecMonAnalysisEngineStatus,
       "cidsHealthSecMonCollaborationAppStatus": cidsHealthSecMonCollaborationAppStatus,
       "cidsHealthSecMonByPassMode": cidsHealthSecMonByPassMode,
       "cidsHealthSecMonMissedPktPctAndThresh": cidsHealthSecMonMissedPktPctAndThresh,
       "cidsHealthSecMonAnalysisEngMemPercent": cidsHealthSecMonAnalysisEngMemPercent,
       "cidsHealthSecMonSensorLoad": cidsHealthSecMonSensorLoad,
       "cidsHealthSecMonSensorLoadColor": cidsHealthSecMonSensorLoadColor,
       "cidsHealthSecMonVirtSensorStatusTable": cidsHealthSecMonVirtSensorStatusTable,
       "cidsHealthSecMonVirtSensorStatusEntry": cidsHealthSecMonVirtSensorStatusEntry,
       "cidsHealthSecMonVirtSensorName": cidsHealthSecMonVirtSensorName,
       "cidsHealthSecMonVirtSensorStatus": cidsHealthSecMonVirtSensorStatus,
       "cidsHealthSecMonDataStorageTable": cidsHealthSecMonDataStorageTable,
       "cidsHealthSecMonDataStorageEntry": cidsHealthSecMonDataStorageEntry,
       "cidsHealthSecMonPartitionName": cidsHealthSecMonPartitionName,
       "cidsHealthSecMonTotalPartitionSpace": cidsHealthSecMonTotalPartitionSpace,
       "cidsHealthSecMonUtilizedPartitionSpace": cidsHealthSecMonUtilizedPartitionSpace,
       "ciscoCidsMIBConform": ciscoCidsMIBConform,
       "ciscoCidsMIBCompliances": ciscoCidsMIBCompliances,
       "ciscoCidsMIBCompliance": ciscoCidsMIBCompliance,
       "ciscoCidsMIBComplianceRev1": ciscoCidsMIBComplianceRev1,
       "ciscoCidsMIBComplianceRev2": ciscoCidsMIBComplianceRev2,
       "ciscoCidsMIBComplianceRev3": ciscoCidsMIBComplianceRev3,
       "ciscoCidsMIBComplianceRev4": ciscoCidsMIBComplianceRev4,
       "ciscoCidsMIBGroups": ciscoCidsMIBGroups,
       "ciscoCidsGeneralObjectGroup": ciscoCidsGeneralObjectGroup,
       "ciscoCidsAlertObjectGroup": ciscoCidsAlertObjectGroup,
       "ciscoCidsErrorObjectGroup": ciscoCidsErrorObjectGroup,
       "ciscoCidsNotificationsGroup": ciscoCidsNotificationsGroup,
       "ciscoCidsHealthObjectGroup": ciscoCidsHealthObjectGroup,
       "ciscoCidsGeneralObjectGroupRev1": ciscoCidsGeneralObjectGroupRev1,
       "ciscoCidsAlertObjectGroupRev1": ciscoCidsAlertObjectGroupRev1,
       "ciscoCidsOptionalObjectGroup": ciscoCidsOptionalObjectGroup,
       "ciscoCidsOptionalObjectGroupRev1": ciscoCidsOptionalObjectGroupRev1,
       "ciscoCidsOptionalObjectGroupRev2": ciscoCidsOptionalObjectGroupRev2,
       "ciscoCidsAlertObjectGroupRev2": ciscoCidsAlertObjectGroupRev2,
       "ciscoCidsHealthObjectGroupRev1": ciscoCidsHealthObjectGroupRev1,
       "ciscoCidsOptionalObjectGroupRev3": ciscoCidsOptionalObjectGroupRev3,
       "ciscoCidsNotificationsGroupRev1": ciscoCidsNotificationsGroupRev1}
)
