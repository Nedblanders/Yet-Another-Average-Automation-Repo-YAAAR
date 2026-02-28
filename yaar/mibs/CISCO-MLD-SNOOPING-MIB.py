# SNMP MIB module (CISCO-MLD-SNOOPING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MLD-SNOOPING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:11 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMldSnoopingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721)
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIB.setRevisions(
        ("2010-07-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIB.setLastUpdated("201007020000Z")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIB.setDescription("This MIB module defines objects that describe IGMP/MLD snooping. It provides remote network management system the ability to manage the IGMP/MLD Snooping feature when snooping is operating at the system and port level. Virtual systems and related ports data can be accessed by NMS using appropriate SNMP context. E.g. in order to access data related to a particular L2VPN bridge domain system, the user shall specify on the SNMP request the SNMP context related to that particular bridge domain. Glossary of terms: GMI - Group Management Interval; it controls when the IGMP/MLD snooping expires stale group membership states. L2VPN - Layer 2 Virtual Private Network. IGMP - Internet Group Management Protocol. MLD - Multicast Listener Discovery. MRT - Max Response Time. TTL - Time To Live. PIM - Protocol Independent Multicast. TCN - Topology Change Notification. Querier - External IGMP/MLD router sending out queries which are flooded in the system (e.g a bridge domain). Internal Querier - Virtual Querier that solicits periodic membership reports by sending IGMP/MLD general queries out of all system ports. Winner/Looser Querier - A system can only have one active querier at a time, if the internal querier receives queries from another querier it performs querier election, the lowest IP address wins. G-Query - General IGMP/MLD Query. Solicitation - a global leave message with a NULL group multicast address, when the upstream router receives this solicitation, it immediately issues an general query.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoMldPortType(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("interface", 2),
          ("pw", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents a bridge domain member type: 'unknown' The device is unable to ascertain the bridge domain member. 'interface' The bridge domain member is an interface represented by a row in the ifTable (defined by the IF-MIB [RFC2863]. 'pw' The bridge domain member is a L2VPN pseudowire represented by a row in the cpwVcTable (defined by the CISCO-IETF-PW-MIB). With the exception of the values 'unknown', each definition of a concrete CiscoMldPortType value MUST have a corresponding textual convention for use with the particular type of bridge domain member. To support future extensions, a MIB module SHOULD NOT sub-type the CiscoMldPortType textual convention in an object type definition. However, a compliance statement MAY sub-type it in order to require only a subset of the member types for a compliant implementation. Implementations must ensure that CiscoMldPortType objects and any dependent objects (e.g., CiscoMldPortIdentifier objects) are consistent. For example, an implementation must respond with an 'inconsistentValue' error if an attempt is made to modify a CiscoMldPortType object without changing the corresponding CiscoMldPortIdentifier object."


class CiscoMldPortIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an octet string-value that indicates a bridge domain member. An implementation MUST ALWAYS interpret a CiscoMldPortIdentifier value within the context of a CiscoMldPortType value. Every use of the CiscoMldPortIdentifier textual convention requires the specification of a CiscoMldPortType object to provide the context. A MIB module SHOULD logically register the CiscoMldPortType object before the CiscoMldPortIdentifier object(s). The value of a CiscoMldPortIdentifier object MUST BE the null string if the value of the CiscoMldPortType object providing the context is 'unknown'. Implementations must ensure that a CiscoMldPortIdentifier object remains consistent with the CiscoMldPortType object providing the context. For example, an implementation must respond with an 'inconsistentValue' error if an attempt is made to modify a CiscoMldPortIdentifier object without changing the corresponding CiscoMldPortType object."


class CiscoMldPortInterface(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an octet string-value identifying a row in ifTable (defined by the IF-MIB [RFC2863]). Octets Contents Encoding ========================================= 4 ifIndex-value network-byte order The corresponding CiscoMldPortType value is 'interface'. A MIB module SHOULD NOT directly use this textual convention in defining object, as it restricts bridge domain members to specific type. However, if a MIB module does chose to directly use the textual convention, it MAY chose to do so without a CiscoMldPortType object to define the context, since this textual convention implies the context."


class CiscoMldPortPseudowire(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an octet string-value identifying a row in the cpwVcTable (defined by the CISCO-IETF-PW-MIB). Octets Contents Encoding ========================================= 4 cpwVcIndex-value network-byte order The corresponding CiscoMldPortType value is 'pw'. A MIB module SHOULD NOT directly use this textual convention in defining object, as it restricts bridge domain members to specific type. However, if a MIB module does chose to directly use the textual convention, it MAY chose to do so without a CiscoMldPortType object to define the context, since this textual convention implies the context."


class CiscoMldSnoopingVersion(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("v1", 1),
          ("v2", 2),
          ("v3", 3),
          ("unknown", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that represents the IGMP/MLD snooping version: 'v1' - version 1 'v2' - version 2 'v3' - version 3 'unknown' - the system is not able to determine the version"


# MIB Managed Objects in the order of their OIDs

_CiscoMldSnoopingMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMldSnoopingMIBNotifs = _CiscoMldSnoopingMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 0)
)
_CiscoMldSnoopingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMldSnoopingMIBObjects = _CiscoMldSnoopingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1)
)
_CmsConfiguration_ObjectIdentity = ObjectIdentity
cmsConfiguration = _CmsConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1)
)
_CmsProfileTable_Object = MibTable
cmsProfileTable = _CmsProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmsProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileTable.setDescription("This table lists IGMP/MLD configuration for each profile available on the system.")
_CmsProfileEntry_Object = MibTableRow
cmsProfileEntry = _CmsProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1)
)
cmsProfileEntry.setIndexNames(
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsProfileName"),
)
if mibBuilder.loadTexts:
    cmsProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileEntry.setDescription("An entry describes a IGMP/MLD snooping profile; that is a set of configuration parameters that can be applied to either systems or ports. A peer SNMP entity may create a profile by setting an instance of cmsProfileStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of a member link. In these cases, the system must automatically create a row in the cmsProfileTable. A peer SNMP entity may destroy a profile by setting the corresponding instance of cmsProfileStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform actions resulting in the destruction of a profile. In these cases, the system must automatically destroy the corresponding row in the cmsProfileTable.")
_CmsProfileName_Type = SnmpAdminString
_CmsProfileName_Object = MibTableColumn
cmsProfileName = _CmsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 1),
    _CmsProfileName_Type()
)
cmsProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileName.setDescription("This object indicates a text string defining the name of the profile identified by cmsProfileIndex.")
_CmsProfileStatus_Type = RowStatus
_CmsProfileStatus_Object = MibTableColumn
cmsProfileStatus = _CmsProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 2),
    _CmsProfileStatus_Type()
)
cmsProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileStatus.setDescription("This object specifies the status of the row. The following columns must be valid before activating a row: - cmsProfileStorageType - cmsProfileSnoopMinVersion - cmsProfileIPAddrType - cmsProfileIPAddress - cmsProfileRobustnessVariable - cmsProfileInternalQuerier - cmsProfileLastMemberQueryCount - cmsProfileLastMemberQueryInterval - cmsProfileProxyReporting - cmsProfileReportSuppression - cmsProfileUnsolicitedReportTimer - cmsProfileFloodQueryCount - cmsProfileQuerySolicit - cmsProfileTTLCheck - cmsProfileRouterAlertCheck - cmsProfileIntQuerierMaxRespTime - cmsProfileIntQuerierQueryInterval - cmsProfileIntQuerierRobustnessVar - cmsProfileIntQuerierTCNQueryCount - cmsProfileIntQuerierTCNQueryIntrvl - cmsProfileIntQuerierExpiry - cmsProfileIntQuerierVersion - cmsProfileRouterGuard - cmsProfileStaticMRouter - cmsProfileImmediateLeave However, these objects specify valid default values. Thus, it is possible to use create-and-go row creation semantics without setting additional columns. An implementation must allow an EMS/NMS to modify any column when this column is 'active'")


class _CmsProfileStorageType_Type(StorageType):
    """Custom type cmsProfileStorageType based on StorageType"""
    defaultValue = 2


_CmsProfileStorageType_Type.__name__ = "StorageType"
_CmsProfileStorageType_Object = MibTableColumn
cmsProfileStorageType = _CmsProfileStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 3),
    _CmsProfileStorageType_Type()
)
cmsProfileStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileStorageType.setDescription("This object specifies the storage type of this conceptual row.")


class _CmsProfileSnoopMinVersion_Type(CiscoMldSnoopingVersion):
    """Custom type cmsProfileSnoopMinVersion based on CiscoMldSnoopingVersion"""
    defaultValue = 3


_CmsProfileSnoopMinVersion_Type.__name__ = "CiscoMldSnoopingVersion"
_CmsProfileSnoopMinVersion_Object = MibTableColumn
cmsProfileSnoopMinVersion = _CmsProfileSnoopMinVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 4),
    _CmsProfileSnoopMinVersion_Type()
)
cmsProfileSnoopMinVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileSnoopMinVersion.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileSnoopMinVersion.setDescription("This object specifies the minimum IGMP or MLD version supported by snooping in the system where the profile is applied.")


class _CmsProfileIPAddrType_Type(InetAddressType):
    """Custom type cmsProfileIPAddrType based on InetAddressType"""
    defaultValue = 1


_CmsProfileIPAddrType_Type.__name__ = "InetAddressType"
_CmsProfileIPAddrType_Object = MibTableColumn
cmsProfileIPAddrType = _CmsProfileIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 5),
    _CmsProfileIPAddrType_Type()
)
cmsProfileIPAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIPAddrType.setDescription("This object specifies the IP address type (IPv4 or IPv6) for the objects cmsProfileIPAddress")


class _CmsProfileIPAddress_Type(InetAddress):
    """Custom type cmsProfileIPAddress based on InetAddress"""
    defaultHexValue = "00000000"


_CmsProfileIPAddress_Type.__name__ = "InetAddress"
_CmsProfileIPAddress_Object = MibTableColumn
cmsProfileIPAddress = _CmsProfileIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 6),
    _CmsProfileIPAddress_Type()
)
cmsProfileIPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIPAddress.setDescription("This object specifies the system IP address used by IGMP/MLD snooping.")


class _CmsProfileRobustnessVariable_Type(Unsigned32):
    """Custom type cmsProfileRobustnessVariable based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 7),
    )


_CmsProfileRobustnessVariable_Type.__name__ = "Unsigned32"
_CmsProfileRobustnessVariable_Object = MibTableColumn
cmsProfileRobustnessVariable = _CmsProfileRobustnessVariable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 7),
    _CmsProfileRobustnessVariable_Type()
)
cmsProfileRobustnessVariable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileRobustnessVariable.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileRobustnessVariable.setDescription("This object specifies the robustness-variable value used to calculate the group management interval (GMI): GMI = (robustness-variable * query-interval) + MRT")


class _CmsProfileInternalQuerier_Type(TruthValue):
    """Custom type cmsProfileInternalQuerier based on TruthValue"""
    defaultValue = 2


_CmsProfileInternalQuerier_Type.__name__ = "TruthValue"
_CmsProfileInternalQuerier_Object = MibTableColumn
cmsProfileInternalQuerier = _CmsProfileInternalQuerier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 8),
    _CmsProfileInternalQuerier_Type()
)
cmsProfileInternalQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileInternalQuerier.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileInternalQuerier.setDescription("This object specifies the administrative status of the internal querier. A value of 'true' means that the internal querier feature is enabled.")


class _CmsProfileLastMemberQueryCount_Type(Unsigned32):
    """Custom type cmsProfileLastMemberQueryCount based on Unsigned32"""
    defaultValue = 2


_CmsProfileLastMemberQueryCount_Type.__name__ = "Unsigned32"
_CmsProfileLastMemberQueryCount_Object = MibTableColumn
cmsProfileLastMemberQueryCount = _CmsProfileLastMemberQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 9),
    _CmsProfileLastMemberQueryCount_Type()
)
cmsProfileLastMemberQueryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryCount.setUnits("queries")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryCount.setDescription("This object specifies the profile member query count. This value is the number of group-specific queries IGMP/MLD snooping sends, in response to a leave message.")


class _CmsProfileLastMemberQueryInterval_Type(Unsigned32):
    """Custom type cmsProfileLastMemberQueryInterval based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 5000),
    )


_CmsProfileLastMemberQueryInterval_Type.__name__ = "Unsigned32"
_CmsProfileLastMemberQueryInterval_Object = MibTableColumn
cmsProfileLastMemberQueryInterval = _CmsProfileLastMemberQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 10),
    _CmsProfileLastMemberQueryInterval_Type()
)
cmsProfileLastMemberQueryInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmsProfileLastMemberQueryInterval.setDescription("This object specifies the query interval, which should be the time gap between two consecutive group-specific queries.")


class _CmsProfileSuppressReport_Type(TruthValue):
    """Custom type cmsProfileSuppressReport based on TruthValue"""
    defaultValue = 2


_CmsProfileSuppressReport_Type.__name__ = "TruthValue"
_CmsProfileSuppressReport_Object = MibTableColumn
cmsProfileSuppressReport = _CmsProfileSuppressReport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 11),
    _CmsProfileSuppressReport_Type()
)
cmsProfileSuppressReport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileSuppressReport.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileSuppressReport.setDescription("This object specifies the configuration status of the report suppression feature. A value of 'true' means that the reports are suppressed.")


class _CmsProfileUnsolicitedReportTimer_Type(Unsigned32):
    """Custom type cmsProfileUnsolicitedReportTimer based on Unsigned32"""
    defaultValue = 100


_CmsProfileUnsolicitedReportTimer_Type.__name__ = "Unsigned32"
_CmsProfileUnsolicitedReportTimer_Object = MibTableColumn
cmsProfileUnsolicitedReportTimer = _CmsProfileUnsolicitedReportTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 12),
    _CmsProfileUnsolicitedReportTimer_Type()
)
cmsProfileUnsolicitedReportTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileUnsolicitedReportTimer.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileUnsolicitedReportTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmsProfileUnsolicitedReportTimer.setDescription("This object specifies the unsolicited report timer interval in minutes. The reports are forwarded at random intervals within the timeframe configured.")


class _CmsProfileFloodQueryCount_Type(Unsigned32):
    """Custom type cmsProfileFloodQueryCount based on Unsigned32"""
    defaultValue = 1


_CmsProfileFloodQueryCount_Type.__name__ = "Unsigned32"
_CmsProfileFloodQueryCount_Object = MibTableColumn
cmsProfileFloodQueryCount = _CmsProfileFloodQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 13),
    _CmsProfileFloodQueryCount_Type()
)
cmsProfileFloodQueryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileFloodQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileFloodQueryCount.setDescription("This object specifies the number of general queries for which the multicast traffic is flooded following a topology change notification, thus influencing the refresh period.")


class _CmsProfileQuerySolicit_Type(TruthValue):
    """Custom type cmsProfileQuerySolicit based on TruthValue"""
    defaultValue = 2


_CmsProfileQuerySolicit_Type.__name__ = "TruthValue"
_CmsProfileQuerySolicit_Object = MibTableColumn
cmsProfileQuerySolicit = _CmsProfileQuerySolicit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 14),
    _CmsProfileQuerySolicit_Type()
)
cmsProfileQuerySolicit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileQuerySolicit.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileQuerySolicit.setDescription("This object specifies the query solicit administrative status. A value of 'true' means that the feature is enabled.")


class _CmsProfileTTLCheck_Type(TruthValue):
    """Custom type cmsProfileTTLCheck based on TruthValue"""
    defaultValue = 2


_CmsProfileTTLCheck_Type.__name__ = "TruthValue"
_CmsProfileTTLCheck_Object = MibTableColumn
cmsProfileTTLCheck = _CmsProfileTTLCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 15),
    _CmsProfileTTLCheck_Type()
)
cmsProfileTTLCheck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileTTLCheck.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileTTLCheck.setDescription("This object specifies administrative status of the time-to-live (TTL) check feature. A value of 'true', means IGMP/MLD snooping processes all packets by examining the TTL field in the header.")


class _CmsProfileRouterAlertCheck_Type(TruthValue):
    """Custom type cmsProfileRouterAlertCheck based on TruthValue"""
    defaultValue = 2


_CmsProfileRouterAlertCheck_Type.__name__ = "TruthValue"
_CmsProfileRouterAlertCheck_Object = MibTableColumn
cmsProfileRouterAlertCheck = _CmsProfileRouterAlertCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 16),
    _CmsProfileRouterAlertCheck_Type()
)
cmsProfileRouterAlertCheck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileRouterAlertCheck.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileRouterAlertCheck.setDescription("This object specifies the administrative status of the alert check feature. A value of 'true', means IGMP/MLD snooping performs the validation before processing the message.")


class _CmsProfileIntQuerierMaxRespTime_Type(Unsigned32):
    """Custom type cmsProfileIntQuerierMaxRespTime based on Unsigned32"""
    defaultValue = 1


_CmsProfileIntQuerierMaxRespTime_Type.__name__ = "Unsigned32"
_CmsProfileIntQuerierMaxRespTime_Object = MibTableColumn
cmsProfileIntQuerierMaxRespTime = _CmsProfileIntQuerierMaxRespTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 17),
    _CmsProfileIntQuerierMaxRespTime_Type()
)
cmsProfileIntQuerierMaxRespTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierMaxRespTime.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierMaxRespTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierMaxRespTime.setDescription("This object indicates the maximum time the querier can take to reply to a query. It is used in order to calculate the Group Management Interval (GMI): GMI = (robustness-variable * query-interval) + MRT")


class _CmsProfileIntQuerierQueryInterval_Type(Unsigned32):
    """Custom type cmsProfileIntQuerierQueryInterval based on Unsigned32"""
    defaultValue = 1


_CmsProfileIntQuerierQueryInterval_Type.__name__ = "Unsigned32"
_CmsProfileIntQuerierQueryInterval_Object = MibTableColumn
cmsProfileIntQuerierQueryInterval = _CmsProfileIntQuerierQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 18),
    _CmsProfileIntQuerierQueryInterval_Type()
)
cmsProfileIntQuerierQueryInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierQueryInterval.setDescription("This object specifies the internal querier query interval, which should be the time gap between two consecutive queries. It is used in order to calculate the Group Management Interval (GMI): GMI = (robustness-variable * query-interval) + MRT")


class _CmsProfileIntQuerierTCNQueryCount_Type(Unsigned32):
    """Custom type cmsProfileIntQuerierTCNQueryCount based on Unsigned32"""
    defaultValue = 0


_CmsProfileIntQuerierTCNQueryCount_Type.__name__ = "Unsigned32"
_CmsProfileIntQuerierTCNQueryCount_Object = MibTableColumn
cmsProfileIntQuerierTCNQueryCount = _CmsProfileIntQuerierTCNQueryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 19),
    _CmsProfileIntQuerierTCNQueryCount_Type()
)
cmsProfileIntQuerierTCNQueryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierTCNQueryCount.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierTCNQueryCount.setDescription("This object specifies the Topopogy Change Notification query count for the internal querier.")


class _CmsProfileIntQuerierTCNQueryInterval_Type(Unsigned32):
    """Custom type cmsProfileIntQuerierTCNQueryInterval based on Unsigned32"""
    defaultValue = 1


_CmsProfileIntQuerierTCNQueryInterval_Type.__name__ = "Unsigned32"
_CmsProfileIntQuerierTCNQueryInterval_Object = MibTableColumn
cmsProfileIntQuerierTCNQueryInterval = _CmsProfileIntQuerierTCNQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 20),
    _CmsProfileIntQuerierTCNQueryInterval_Type()
)
cmsProfileIntQuerierTCNQueryInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierTCNQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierTCNQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierTCNQueryInterval.setDescription("This object specifies the internal querier TCN query interval, which should be the time gap between two consecutive TCN queries")


class _CmsProfileIntQuerierExpiry_Type(Unsigned32):
    """Custom type cmsProfileIntQuerierExpiry based on Unsigned32"""
    defaultValue = 60


_CmsProfileIntQuerierExpiry_Type.__name__ = "Unsigned32"
_CmsProfileIntQuerierExpiry_Object = MibTableColumn
cmsProfileIntQuerierExpiry = _CmsProfileIntQuerierExpiry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 21),
    _CmsProfileIntQuerierExpiry_Type()
)
cmsProfileIntQuerierExpiry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierExpiry.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierExpiry.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierExpiry.setDescription("This object specifies the internal querier time out; that is the timer set by the internal querier after an election procedure where the internal query results as loser. If this timer expires before another query is received from the election winner, the internal querier becomes the active querier.")


class _CmsProfileIntQuerierVersion_Type(CiscoMldSnoopingVersion):
    """Custom type cmsProfileIntQuerierVersion based on CiscoMldSnoopingVersion"""
    defaultValue = 3


_CmsProfileIntQuerierVersion_Type.__name__ = "CiscoMldSnoopingVersion"
_CmsProfileIntQuerierVersion_Object = MibTableColumn
cmsProfileIntQuerierVersion = _CmsProfileIntQuerierVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 22),
    _CmsProfileIntQuerierVersion_Type()
)
cmsProfileIntQuerierVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierVersion.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileIntQuerierVersion.setDescription("This object specifies the internal querier version")


class _CmsProfileRouterGuard_Type(TruthValue):
    """Custom type cmsProfileRouterGuard based on TruthValue"""
    defaultValue = 2


_CmsProfileRouterGuard_Type.__name__ = "TruthValue"
_CmsProfileRouterGuard_Object = MibTableColumn
cmsProfileRouterGuard = _CmsProfileRouterGuard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 23),
    _CmsProfileRouterGuard_Type()
)
cmsProfileRouterGuard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileRouterGuard.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileRouterGuard.setDescription("This object specifies the IGMP/MLD snooping router guard configuration status. A value of 'true' means that a port cannot be dynamically discovered as an mrouter")


class _CmsProfileStaticMRouter_Type(TruthValue):
    """Custom type cmsProfileStaticMRouter based on TruthValue"""
    defaultValue = 2


_CmsProfileStaticMRouter_Type.__name__ = "TruthValue"
_CmsProfileStaticMRouter_Object = MibTableColumn
cmsProfileStaticMRouter = _CmsProfileStaticMRouter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 24),
    _CmsProfileStaticMRouter_Type()
)
cmsProfileStaticMRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileStaticMRouter.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileStaticMRouter.setDescription("This object specifies the static multicast router administrative status. A value of 'true' means that the feature is enabled.")


class _CmsProfileImmediateLeave_Type(TruthValue):
    """Custom type cmsProfileImmediateLeave based on TruthValue"""
    defaultValue = 2


_CmsProfileImmediateLeave_Type.__name__ = "TruthValue"
_CmsProfileImmediateLeave_Object = MibTableColumn
cmsProfileImmediateLeave = _CmsProfileImmediateLeave_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 1, 1, 25),
    _CmsProfileImmediateLeave_Type()
)
cmsProfileImmediateLeave.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsProfileImmediateLeave.setStatus("current")
if mibBuilder.loadTexts:
    cmsProfileImmediateLeave.setDescription("This object specifies the immediate leave administrative status. A value of 'true' means that IGMP/MLD snooping will remove a Layer 2 interface from the forwarding table entry immediately, without first sending group-specific queries to the port.")
_CmsConfigPortTable_Object = MibTable
cmsConfigPortTable = _CmsConfigPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cmsConfigPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigPortTable.setDescription("This table lists snooping configuration for each port.")
_CmsConfigPortEntry_Object = MibTableRow
cmsConfigPortEntry = _CmsConfigPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1)
)
cmsConfigPortEntry.setIndexNames(
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortType"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortId"),
)
if mibBuilder.loadTexts:
    cmsConfigPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigPortEntry.setDescription("An entry describes the configuration associated with a port. A peer SNMP entity may create a port config by setting an instance of cmsConfigPortStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of a member link. In these cases, the system must automatically create a row in the cmsConfigPortTable. A peer SNMP entity may destroy a port config by setting the corresponding instance of cmsConfigPortStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform actions resulting in the destruction of a profile. In these cases, the system must automatically destroy the corresponding row in the cmsConfigPortTable.")
_CmsPortType_Type = CiscoMldPortType
_CmsPortType_Object = MibTableColumn
cmsPortType = _CmsPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1, 1),
    _CmsPortType_Type()
)
cmsPortType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsPortType.setStatus("current")
if mibBuilder.loadTexts:
    cmsPortType.setDescription("This object indicates the port type.")
_CmsPortId_Type = CiscoMldPortIdentifier
_CmsPortId_Object = MibTableColumn
cmsPortId = _CmsPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1, 2),
    _CmsPortId_Type()
)
cmsPortId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsPortId.setStatus("current")
if mibBuilder.loadTexts:
    cmsPortId.setDescription("This object indentifies the port. Depending on the cmsPortType this object will uniquely identify the port accordingly with the definition of the TC CiscoMldPortIdentifier.")
_CmsConfigPortStatus_Type = RowStatus
_CmsConfigPortStatus_Object = MibTableColumn
cmsConfigPortStatus = _CmsConfigPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1, 3),
    _CmsConfigPortStatus_Type()
)
cmsConfigPortStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsConfigPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigPortStatus.setDescription("This object specifies the status of the row. The following columns must be valid before activating a row: - cmsConfigPortProfileName However, this objects specify a valid default value. Thus, it is possible to use create-and-go row creation semantics without setting additional columns. An implementation must allow an EMS/NMS to modify any column when this column is 'active'")


class _CmsConfigPortStorageType_Type(StorageType):
    """Custom type cmsConfigPortStorageType based on StorageType"""
    defaultValue = 2


_CmsConfigPortStorageType_Type.__name__ = "StorageType"
_CmsConfigPortStorageType_Object = MibTableColumn
cmsConfigPortStorageType = _CmsConfigPortStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1, 4),
    _CmsConfigPortStorageType_Type()
)
cmsConfigPortStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsConfigPortStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigPortStorageType.setDescription("This object specifies the storage type of this conceptual row.")


class _CmsConfigPortProfileName_Type(SnmpAdminString):
    """Custom type cmsConfigPortProfileName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CmsConfigPortProfileName_Type.__name__ = "SnmpAdminString"
_CmsConfigPortProfileName_Object = MibTableColumn
cmsConfigPortProfileName = _CmsConfigPortProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 2, 1, 5),
    _CmsConfigPortProfileName_Type()
)
cmsConfigPortProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmsConfigPortProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigPortProfileName.setDescription("This object specifies the name of the profile contained by the cmsProfileTable associated with the system port identified by the table entry indices.")


class _CmsConfigSystemProfileName_Type(SnmpAdminString):
    """Custom type cmsConfigSystemProfileName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CmsConfigSystemProfileName_Type.__name__ = "SnmpAdminString"
_CmsConfigSystemProfileName_Object = MibScalar
cmsConfigSystemProfileName = _CmsConfigSystemProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 1, 3),
    _CmsConfigSystemProfileName_Type()
)
cmsConfigSystemProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsConfigSystemProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cmsConfigSystemProfileName.setDescription("This object indicates the IGMP/MLD profile name associated to the system. It corresponds to an entry on cmsProfileTable where the complete set of configuration parameters are stored.")
_CmsSystemInfo_ObjectIdentity = ObjectIdentity
cmsSystemInfo = _CmsSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 2)
)
_CmsOperInfo_ObjectIdentity = ObjectIdentity
cmsOperInfo = _CmsOperInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3)
)
_CmsQuerierIPAddrType_Type = InetAddressType
_CmsQuerierIPAddrType_Object = MibScalar
cmsQuerierIPAddrType = _CmsQuerierIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 1),
    _CmsQuerierIPAddrType_Type()
)
cmsQuerierIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierIPAddrType.setDescription("This object indicates the IP address type (IPv4 or IPv6) of cmsQuerierIPAddr.")
_CmsQuerierIPAddr_Type = InetAddress
_CmsQuerierIPAddr_Object = MibScalar
cmsQuerierIPAddr = _CmsQuerierIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 2),
    _CmsQuerierIPAddr_Type()
)
cmsQuerierIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierIPAddr.setDescription("This object indicates the IP address of the querier.")
_CmsQuerierPortType_Type = CiscoMldPortType
_CmsQuerierPortType_Object = MibScalar
cmsQuerierPortType = _CmsQuerierPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 3),
    _CmsQuerierPortType_Type()
)
cmsQuerierPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierPortType.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierPortType.setDescription("This object indicates the port type of the querier.")
_CmsQuerierPortId_Type = CiscoMldPortIdentifier
_CmsQuerierPortId_Object = MibScalar
cmsQuerierPortId = _CmsQuerierPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 4),
    _CmsQuerierPortId_Type()
)
cmsQuerierPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierPortId.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierPortId.setDescription("This object indicates the port identifier of the querier; that is the port through which the querier's queries are received on the system.")
_CmsQuerierVersion_Type = CiscoMldSnoopingVersion
_CmsQuerierVersion_Object = MibScalar
cmsQuerierVersion = _CmsQuerierVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 5),
    _CmsQuerierVersion_Type()
)
cmsQuerierVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierVersion.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierVersion.setDescription("This object indicates the querier IGMP/MLD snooping version.")
_CmsQuerierQueryInterval_Type = Unsigned32
_CmsQuerierQueryInterval_Object = MibScalar
cmsQuerierQueryInterval = _CmsQuerierQueryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 6),
    _CmsQuerierQueryInterval_Type()
)
cmsQuerierQueryInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsQuerierQueryInterval.setDescription("This object indicates the querier interval, which is the time gap between two consecutive queries.")
_CmsQuerierRobustness_Type = Unsigned32
_CmsQuerierRobustness_Object = MibScalar
cmsQuerierRobustness = _CmsQuerierRobustness_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 7),
    _CmsQuerierRobustness_Type()
)
cmsQuerierRobustness.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierRobustness.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierRobustness.setDescription("This object indicates the querier robustness variable.")
_CmsQuerierMaxRespTime_Type = Unsigned32
_CmsQuerierMaxRespTime_Object = MibScalar
cmsQuerierMaxRespTime = _CmsQuerierMaxRespTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 8),
    _CmsQuerierMaxRespTime_Type()
)
cmsQuerierMaxRespTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierMaxRespTime.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierMaxRespTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsQuerierMaxRespTime.setDescription("This object indicates the maximum time the querier can take to reply to a query.")
_CmsQuerierTimeSinceLastGQuery_Type = Unsigned32
_CmsQuerierTimeSinceLastGQuery_Object = MibScalar
cmsQuerierTimeSinceLastGQuery = _CmsQuerierTimeSinceLastGQuery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 9),
    _CmsQuerierTimeSinceLastGQuery_Type()
)
cmsQuerierTimeSinceLastGQuery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsQuerierTimeSinceLastGQuery.setStatus("current")
if mibBuilder.loadTexts:
    cmsQuerierTimeSinceLastGQuery.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsQuerierTimeSinceLastGQuery.setDescription("This object indicates for the querier the time interval since the last general query.")
_CmsMcastInfoTable_Object = MibTable
cmsMcastInfoTable = _CmsMcastInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10)
)
if mibBuilder.loadTexts:
    cmsMcastInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoTable.setDescription("This table lists the snooping multicast operational data for group/source addresses associated to a port.")
_CmsMcastInfoEntry_Object = MibTableRow
cmsMcastInfoEntry = _CmsMcastInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1)
)
cmsMcastInfoEntry.setIndexNames(
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortType"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortId"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoGroupAddrType"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoGroupAddr"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoSourceAddr"),
)
if mibBuilder.loadTexts:
    cmsMcastInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoEntry.setDescription("An entry describes the multicast operational data for the group/source addresses associated to a port. The system creates a row in this table for each port and group/source address configured on the snooping profile associated to that port. The system destroy a row on this table when the related group/source configuration is removed form the profile associated to that port. If a port is associated with a profile not defining any static group/source there will not be any entry for that port on this table.")
_CmsMcastInfoGroupAddrType_Type = InetAddressType
_CmsMcastInfoGroupAddrType_Object = MibTableColumn
cmsMcastInfoGroupAddrType = _CmsMcastInfoGroupAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 1),
    _CmsMcastInfoGroupAddrType_Type()
)
cmsMcastInfoGroupAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupAddrType.setDescription("This object indicates the IP version of cmsMcastGroupAddr and cmsMcastSourceAddr")
_CmsMcastInfoGroupAddr_Type = InetAddress
_CmsMcastInfoGroupAddr_Object = MibTableColumn
cmsMcastInfoGroupAddr = _CmsMcastInfoGroupAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 2),
    _CmsMcastInfoGroupAddr_Type()
)
cmsMcastInfoGroupAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupAddr.setDescription("This object uniquely identifies the IP address of the multicast group observed through IGMP/MLD snooping.")
_CmsMcastInfoSourceAddr_Type = InetAddress
_CmsMcastInfoSourceAddr_Object = MibTableColumn
cmsMcastInfoSourceAddr = _CmsMcastInfoSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 3),
    _CmsMcastInfoSourceAddr_Type()
)
cmsMcastInfoSourceAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmsMcastInfoSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoSourceAddr.setDescription("This object indicates the IP address of a IGMP/MLD snooping source")


class _CmsMcastInfoGroupFilter_Type(Integer32):
    """Custom type cmsMcastInfoGroupFilter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("exclude", 1),
          ("include", 2))
    )


_CmsMcastInfoGroupFilter_Type.__name__ = "Integer32"
_CmsMcastInfoGroupFilter_Object = MibTableColumn
cmsMcastInfoGroupFilter = _CmsMcastInfoGroupFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 4),
    _CmsMcastInfoGroupFilter_Type()
)
cmsMcastInfoGroupFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupFilter.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoGroupFilter.setDescription("This object indicates the multicast group filter associated with the group/source related to the indices. - 'exclude': The group filter mode is set to exclude. - 'include': The group filter mode is set to include.")
_CmsMcastInfoExpiry_Type = Unsigned32
_CmsMcastInfoExpiry_Object = MibTableColumn
cmsMcastInfoExpiry = _CmsMcastInfoExpiry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 5),
    _CmsMcastInfoExpiry_Type()
)
cmsMcastInfoExpiry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsMcastInfoExpiry.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoExpiry.setUnits("seconds")
if mibBuilder.loadTexts:
    cmsMcastInfoExpiry.setReference("RFC3376, Section 8.4. Group Membership Interval")
if mibBuilder.loadTexts:
    cmsMcastInfoExpiry.setDescription("This object indicates the multicast group expiry time. When this timer expires the group membership is removed from the port.")


class _CmsMcastInfoFlag_Type(Integer32):
    """Custom type cmsMcastInfoFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("staticAndDynamic", 3),
          ("unknown", 4))
    )


_CmsMcastInfoFlag_Type.__name__ = "Integer32"
_CmsMcastInfoFlag_Object = MibTableColumn
cmsMcastInfoFlag = _CmsMcastInfoFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 10, 1, 6),
    _CmsMcastInfoFlag_Type()
)
cmsMcastInfoFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsMcastInfoFlag.setStatus("current")
if mibBuilder.loadTexts:
    cmsMcastInfoFlag.setDescription("This object indicates the multicast flag associated with the group/source related to the indices: 'static' - The group state is configured via snooping profile 'dynamic' - The group state is learnt as a result of receiving IGMP/MLD reports. 'staticAndDynamic' - The group state is both statically configured via snooping profile and learnt as a result of receiving IGMP/MLD reports. 'unknown' - The group state is not known.")
_CmsMRouterPortInfoTable_Object = MibTable
cmsMRouterPortInfoTable = _CmsMRouterPortInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 11)
)
if mibBuilder.loadTexts:
    cmsMRouterPortInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cmsMRouterPortInfoTable.setDescription("This table provides IGMP/MLD snooping operational data for the multicast router ports available on the system.")
_CmsMRouterPortInfoEntry_Object = MibTableRow
cmsMRouterPortInfoEntry = _CmsMRouterPortInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 11, 1)
)
cmsMRouterPortInfoEntry.setIndexNames(
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortType"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortId"),
)
if mibBuilder.loadTexts:
    cmsMRouterPortInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmsMRouterPortInfoEntry.setDescription("A conceptual row in the cmsMRouterPortInfoTable. There is an entry in this table for each port where IGMP/MLD snooping is configured on the system.")


class _CmsMRouterType_Type(Integer32):
    """Custom type cmsMRouterType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("staticAndDynamic", 3),
          ("unknown", 4))
    )


_CmsMRouterType_Type.__name__ = "Integer32"
_CmsMRouterType_Object = MibTableColumn
cmsMRouterType = _CmsMRouterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 3, 11, 1, 1),
    _CmsMRouterType_Type()
)
cmsMRouterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsMRouterType.setStatus("current")
if mibBuilder.loadTexts:
    cmsMRouterType.setDescription("This object indicates the multicast router type for the port identified by the indices. 'dynamic' - indicates that the mrouter port is dynamically discovered by the system. 'static' - indicates that the mrouter ports is statically configured. 'staticAndDynamic' - indicates that the mrouter port is both static and dynamic at the same time. 'unknown' - indicates that the mrouter type is not known")
_CmsSystemStats_ObjectIdentity = ObjectIdentity
cmsSystemStats = _CmsSystemStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4)
)
_CmsSysIntQuerierRxGeneralQueries_Type = Counter32
_CmsSysIntQuerierRxGeneralQueries_Object = MibScalar
cmsSysIntQuerierRxGeneralQueries = _CmsSysIntQuerierRxGeneralQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 1),
    _CmsSysIntQuerierRxGeneralQueries_Type()
)
cmsSysIntQuerierRxGeneralQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueries.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueries.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueries.setDescription("This object indicates the number of general queries received by the internal querier.")
_CmsSysIntQuerierRxGeneralQueriesWhenDisabled_Type = Counter32
_CmsSysIntQuerierRxGeneralQueriesWhenDisabled_Object = MibScalar
cmsSysIntQuerierRxGeneralQueriesWhenDisabled = _CmsSysIntQuerierRxGeneralQueriesWhenDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 2),
    _CmsSysIntQuerierRxGeneralQueriesWhenDisabled_Type()
)
cmsSysIntQuerierRxGeneralQueriesWhenDisabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesWhenDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesWhenDisabled.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesWhenDisabled.setDescription("This object indicates the number of general queries received when internal querier is disabled.")
_CmsSysIntQuerierRxGeneralQueriesAsQuerier_Type = Counter32
_CmsSysIntQuerierRxGeneralQueriesAsQuerier_Object = MibScalar
cmsSysIntQuerierRxGeneralQueriesAsQuerier = _CmsSysIntQuerierRxGeneralQueriesAsQuerier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 3),
    _CmsSysIntQuerierRxGeneralQueriesAsQuerier_Type()
)
cmsSysIntQuerierRxGeneralQueriesAsQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsQuerier.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsQuerier.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsQuerier.setDescription("This object indicates the number of general queries received by the internal querier as querier.")
_CmsSysIntQuerierRxGeneralQueriesAsNonQuerier_Type = Counter32
_CmsSysIntQuerierRxGeneralQueriesAsNonQuerier_Object = MibScalar
cmsSysIntQuerierRxGeneralQueriesAsNonQuerier = _CmsSysIntQuerierRxGeneralQueriesAsNonQuerier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 4),
    _CmsSysIntQuerierRxGeneralQueriesAsNonQuerier_Type()
)
cmsSysIntQuerierRxGeneralQueriesAsNonQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsNonQuerier.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsNonQuerier.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsNonQuerier.setDescription("This object indicates the number of general queries received by the internal querier as non querier.")
_CmsSysIntQuerierRxGeneralQueriesAsWinner_Type = Counter32
_CmsSysIntQuerierRxGeneralQueriesAsWinner_Object = MibScalar
cmsSysIntQuerierRxGeneralQueriesAsWinner = _CmsSysIntQuerierRxGeneralQueriesAsWinner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 5),
    _CmsSysIntQuerierRxGeneralQueriesAsWinner_Type()
)
cmsSysIntQuerierRxGeneralQueriesAsWinner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsWinner.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsWinner.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsWinner.setDescription("This object indicates the number of general queries received by the internal querier as winner.")
_CmsSysIntQuerierRxGeneralQueriesAsLoser_Type = Counter32
_CmsSysIntQuerierRxGeneralQueriesAsLoser_Object = MibScalar
cmsSysIntQuerierRxGeneralQueriesAsLoser = _CmsSysIntQuerierRxGeneralQueriesAsLoser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 6),
    _CmsSysIntQuerierRxGeneralQueriesAsLoser_Type()
)
cmsSysIntQuerierRxGeneralQueriesAsLoser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsLoser.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsLoser.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGeneralQueriesAsLoser.setDescription("This object indicates the number of general queries received by the internal querier as loser.")
_CmsSysIntQuerierRxGlobalLeaves_Type = Counter32
_CmsSysIntQuerierRxGlobalLeaves_Object = MibScalar
cmsSysIntQuerierRxGlobalLeaves = _CmsSysIntQuerierRxGlobalLeaves_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 7),
    _CmsSysIntQuerierRxGlobalLeaves_Type()
)
cmsSysIntQuerierRxGlobalLeaves.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeaves.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeaves.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeaves.setDescription("This object indicates the number of global leaves received.")
_CmsSysIntQuerierRxGlobalLeavesWhenDisabled_Type = Counter32
_CmsSysIntQuerierRxGlobalLeavesWhenDisabled_Object = MibScalar
cmsSysIntQuerierRxGlobalLeavesWhenDisabled = _CmsSysIntQuerierRxGlobalLeavesWhenDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 8),
    _CmsSysIntQuerierRxGlobalLeavesWhenDisabled_Type()
)
cmsSysIntQuerierRxGlobalLeavesWhenDisabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesWhenDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesWhenDisabled.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesWhenDisabled.setDescription("This object indicates the number of global leaves received when internal querier is disabled.")
_CmsSysIntQuerierRxGlobalLeavsAsNonQuerier_Type = Counter32
_CmsSysIntQuerierRxGlobalLeavsAsNonQuerier_Object = MibScalar
cmsSysIntQuerierRxGlobalLeavsAsNonQuerier = _CmsSysIntQuerierRxGlobalLeavsAsNonQuerier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 9),
    _CmsSysIntQuerierRxGlobalLeavsAsNonQuerier_Type()
)
cmsSysIntQuerierRxGlobalLeavsAsNonQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavsAsNonQuerier.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavsAsNonQuerier.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavsAsNonQuerier.setDescription("This objects indicates the number of global leaves received as non querier.")
_CmsSysIntQuerierRxGlobalLeavesIgnored_Type = Counter32
_CmsSysIntQuerierRxGlobalLeavesIgnored_Object = MibScalar
cmsSysIntQuerierRxGlobalLeavesIgnored = _CmsSysIntQuerierRxGlobalLeavesIgnored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 10),
    _CmsSysIntQuerierRxGlobalLeavesIgnored_Type()
)
cmsSysIntQuerierRxGlobalLeavesIgnored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesIgnored.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesIgnored.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxGlobalLeavesIgnored.setDescription("This objects indicates the number of global leaves received and ignored.")
_CmsSysIntQuerierRxPimEnabledNotifications_Type = Counter32
_CmsSysIntQuerierRxPimEnabledNotifications_Object = MibScalar
cmsSysIntQuerierRxPimEnabledNotifications = _CmsSysIntQuerierRxPimEnabledNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 11),
    _CmsSysIntQuerierRxPimEnabledNotifications_Type()
)
cmsSysIntQuerierRxPimEnabledNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimEnabledNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimEnabledNotifications.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimEnabledNotifications.setDescription("This object indicates the number of PIM enabled notification received.")
_CmsSysIntQuerierRxPimDisabledNotifications_Type = Counter32
_CmsSysIntQuerierRxPimDisabledNotifications_Object = MibScalar
cmsSysIntQuerierRxPimDisabledNotifications = _CmsSysIntQuerierRxPimDisabledNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 12),
    _CmsSysIntQuerierRxPimDisabledNotifications_Type()
)
cmsSysIntQuerierRxPimDisabledNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimDisabledNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimDisabledNotifications.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxPimDisabledNotifications.setDescription("This object indicates the number of PIM disabled notification received.")
_CmsSysIntQuerierRxLocalQuerySolicitations_Type = Counter32
_CmsSysIntQuerierRxLocalQuerySolicitations_Object = MibScalar
cmsSysIntQuerierRxLocalQuerySolicitations = _CmsSysIntQuerierRxLocalQuerySolicitations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 13),
    _CmsSysIntQuerierRxLocalQuerySolicitations_Type()
)
cmsSysIntQuerierRxLocalQuerySolicitations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxLocalQuerySolicitations.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxLocalQuerySolicitations.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierRxLocalQuerySolicitations.setDescription("This object indicates the number of local query solicitations received.")
_CmsSysIntQuerierTxGeneralQueries_Type = Counter32
_CmsSysIntQuerierTxGeneralQueries_Object = MibScalar
cmsSysIntQuerierTxGeneralQueries = _CmsSysIntQuerierTxGeneralQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 14),
    _CmsSysIntQuerierTxGeneralQueries_Type()
)
cmsSysIntQuerierTxGeneralQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysIntQuerierTxGeneralQueries.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysIntQuerierTxGeneralQueries.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysIntQuerierTxGeneralQueries.setDescription("This object indicates the number of general queries transmitted.")
_CmsSysTrfGeneralQueriesReceived_Type = Counter32
_CmsSysTrfGeneralQueriesReceived_Object = MibScalar
cmsSysTrfGeneralQueriesReceived = _CmsSysTrfGeneralQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 15),
    _CmsSysTrfGeneralQueriesReceived_Type()
)
cmsSysTrfGeneralQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReceived.setDescription("This object indicates the number of general queries received.")
_CmsSysTrfGeneralQueriesReinjected_Type = Counter32
_CmsSysTrfGeneralQueriesReinjected_Object = MibScalar
cmsSysTrfGeneralQueriesReinjected = _CmsSysTrfGeneralQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 16),
    _CmsSysTrfGeneralQueriesReinjected_Type()
)
cmsSysTrfGeneralQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesReinjected.setDescription("This object indicates the number of general querier re-injected.")
_CmsSysTrfGeneralQueriesGenerated_Type = Counter32
_CmsSysTrfGeneralQueriesGenerated_Object = MibScalar
cmsSysTrfGeneralQueriesGenerated = _CmsSysTrfGeneralQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 17),
    _CmsSysTrfGeneralQueriesGenerated_Type()
)
cmsSysTrfGeneralQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGeneralQueriesGenerated.setDescription("This object indicates the number of general queries generated.")
_CmsSysTrfGrpSpecificQueriesReceived_Type = Counter32
_CmsSysTrfGrpSpecificQueriesReceived_Object = MibScalar
cmsSysTrfGrpSpecificQueriesReceived = _CmsSysTrfGrpSpecificQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 18),
    _CmsSysTrfGrpSpecificQueriesReceived_Type()
)
cmsSysTrfGrpSpecificQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReceived.setDescription("This object indicates the number of group specific queries received.")
_CmsSysTrfGrpSpecificQueriesReinjected_Type = Unsigned32
_CmsSysTrfGrpSpecificQueriesReinjected_Object = MibScalar
cmsSysTrfGrpSpecificQueriesReinjected = _CmsSysTrfGrpSpecificQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 19),
    _CmsSysTrfGrpSpecificQueriesReinjected_Type()
)
cmsSysTrfGrpSpecificQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesReinjected.setDescription("This object indicates the number of group specific queries re-injected.")
_CmsSysTrfGrpSpecificQueriesGenerated_Type = Counter32
_CmsSysTrfGrpSpecificQueriesGenerated_Object = MibScalar
cmsSysTrfGrpSpecificQueriesGenerated = _CmsSysTrfGrpSpecificQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 20),
    _CmsSysTrfGrpSpecificQueriesGenerated_Type()
)
cmsSysTrfGrpSpecificQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGrpSpecificQueriesGenerated.setDescription("This object indicates the number of group specific queries generated.")
_CmsSysTrfGSSpecificQueriesReceived_Type = Counter32
_CmsSysTrfGSSpecificQueriesReceived_Object = MibScalar
cmsSysTrfGSSpecificQueriesReceived = _CmsSysTrfGSSpecificQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 21),
    _CmsSysTrfGSSpecificQueriesReceived_Type()
)
cmsSysTrfGSSpecificQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReceived.setDescription("This object indicates the number of group source specific queries received.")
_CmsSysTrfGSSpecificQueriesReinjected_Type = Counter32
_CmsSysTrfGSSpecificQueriesReinjected_Object = MibScalar
cmsSysTrfGSSpecificQueriesReinjected = _CmsSysTrfGSSpecificQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 22),
    _CmsSysTrfGSSpecificQueriesReinjected_Type()
)
cmsSysTrfGSSpecificQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesReinjected.setDescription("This object indicates the number of group source specific queries re-injected.")
_CmsSysTrfGSSpecificQueriesGenerated_Type = Counter32
_CmsSysTrfGSSpecificQueriesGenerated_Object = MibScalar
cmsSysTrfGSSpecificQueriesGenerated = _CmsSysTrfGSSpecificQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 23),
    _CmsSysTrfGSSpecificQueriesGenerated_Type()
)
cmsSysTrfGSSpecificQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGSSpecificQueriesGenerated.setDescription("This object indicates the number of group source specific queries generated.")
_CmsSysTrfV2ReportReceived_Type = Counter32
_CmsSysTrfV2ReportReceived_Object = MibScalar
cmsSysTrfV2ReportReceived = _CmsSysTrfV2ReportReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 24),
    _CmsSysTrfV2ReportReceived_Type()
)
cmsSysTrfV2ReportReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReceived.setDescription("This object indicates the number of V2 reports received.")
_CmsSysTrfV2ReportReinjected_Type = Counter32
_CmsSysTrfV2ReportReinjected_Object = MibScalar
cmsSysTrfV2ReportReinjected = _CmsSysTrfV2ReportReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 25),
    _CmsSysTrfV2ReportReinjected_Type()
)
cmsSysTrfV2ReportReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportReinjected.setDescription("This object indicates the number of V2 reports re-injected.")
_CmsSysTrfV2ReportGenerated_Type = Counter32
_CmsSysTrfV2ReportGenerated_Object = MibScalar
cmsSysTrfV2ReportGenerated = _CmsSysTrfV2ReportGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 26),
    _CmsSysTrfV2ReportGenerated_Type()
)
cmsSysTrfV2ReportGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV2ReportGenerated.setDescription("This object indicates the number of V2 reports generated.")
_CmsSysTrfV3ReportReceived_Type = Counter32
_CmsSysTrfV3ReportReceived_Object = MibScalar
cmsSysTrfV3ReportReceived = _CmsSysTrfV3ReportReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 27),
    _CmsSysTrfV3ReportReceived_Type()
)
cmsSysTrfV3ReportReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReceived.setDescription("This object indicates the number of V3 reports received.")
_CmsSysTrfV3ReportReinjected_Type = Counter32
_CmsSysTrfV3ReportReinjected_Object = MibScalar
cmsSysTrfV3ReportReinjected = _CmsSysTrfV3ReportReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 28),
    _CmsSysTrfV3ReportReinjected_Type()
)
cmsSysTrfV3ReportReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportReinjected.setDescription("This object indicates the number of V3 reports re-injected.")
_CmsSysTrfV3ReportGenerated_Type = Counter32
_CmsSysTrfV3ReportGenerated_Object = MibScalar
cmsSysTrfV3ReportGenerated = _CmsSysTrfV3ReportGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 29),
    _CmsSysTrfV3ReportGenerated_Type()
)
cmsSysTrfV3ReportGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfV3ReportGenerated.setDescription("This object indicates the number of V3 reports generated.")
_CmsSysTrfGlobalLeavesReceived_Type = Counter32
_CmsSysTrfGlobalLeavesReceived_Object = MibScalar
cmsSysTrfGlobalLeavesReceived = _CmsSysTrfGlobalLeavesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 30),
    _CmsSysTrfGlobalLeavesReceived_Type()
)
cmsSysTrfGlobalLeavesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReceived.setDescription("This object indicates the number of global leaves received.")
_CmsSysTrfGlobalLeavesReinjected_Type = Counter32
_CmsSysTrfGlobalLeavesReinjected_Object = MibScalar
cmsSysTrfGlobalLeavesReinjected = _CmsSysTrfGlobalLeavesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 31),
    _CmsSysTrfGlobalLeavesReinjected_Type()
)
cmsSysTrfGlobalLeavesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesReinjected.setDescription("This object indicates the number of global leaves re-injected.")
_CmsSysTrfGlobalLeavesGenerated_Type = Counter32
_CmsSysTrfGlobalLeavesGenerated_Object = MibScalar
cmsSysTrfGlobalLeavesGenerated = _CmsSysTrfGlobalLeavesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 32),
    _CmsSysTrfGlobalLeavesGenerated_Type()
)
cmsSysTrfGlobalLeavesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfGlobalLeavesGenerated.setDescription("This object indicates the number of global leaves generated.")
_CmsSysTrfPIMHellosReceived_Type = Counter32
_CmsSysTrfPIMHellosReceived_Object = MibScalar
cmsSysTrfPIMHellosReceived = _CmsSysTrfPIMHellosReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 33),
    _CmsSysTrfPIMHellosReceived_Type()
)
cmsSysTrfPIMHellosReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReceived.setDescription("This object indicates the number of PIM hellos received.")
_CmsSysTrfPIMHellosReinjected_Type = Counter32
_CmsSysTrfPIMHellosReinjected_Object = MibScalar
cmsSysTrfPIMHellosReinjected = _CmsSysTrfPIMHellosReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 34),
    _CmsSysTrfPIMHellosReinjected_Type()
)
cmsSysTrfPIMHellosReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosReinjected.setDescription("This object indicates the number of PIM hellos re-injected.")
_CmsSysTrfPIMHellosGenerated_Type = Unsigned32
_CmsSysTrfPIMHellosGenerated_Object = MibScalar
cmsSysTrfPIMHellosGenerated = _CmsSysTrfPIMHellosGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 35),
    _CmsSysTrfPIMHellosGenerated_Type()
)
cmsSysTrfPIMHellosGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfPIMHellosGenerated.setDescription("This object indicates the number of PIM hellos generated.")
_CmsSysTrfRxPcktsFlooded_Type = Counter32
_CmsSysTrfRxPcktsFlooded_Object = MibScalar
cmsSysTrfRxPcktsFlooded = _CmsSysTrfRxPcktsFlooded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 36),
    _CmsSysTrfRxPcktsFlooded_Type()
)
cmsSysTrfRxPcktsFlooded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFlooded.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFlooded.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFlooded.setDescription("This object indicates the number of received packets flooded on the system.")
_CmsSysTrfRxPcktsFwdToMembers_Type = Counter32
_CmsSysTrfRxPcktsFwdToMembers_Object = MibScalar
cmsSysTrfRxPcktsFwdToMembers = _CmsSysTrfRxPcktsFwdToMembers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 37),
    _CmsSysTrfRxPcktsFwdToMembers_Type()
)
cmsSysTrfRxPcktsFwdToMembers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMembers.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMembers.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMembers.setDescription("This object indicates the number of received packets forwarded to the snooping members.")
_CmsSysTrfRxPcktsFwdToMrouters_Type = Counter32
_CmsSysTrfRxPcktsFwdToMrouters_Object = MibScalar
cmsSysTrfRxPcktsFwdToMrouters = _CmsSysTrfRxPcktsFwdToMrouters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 38),
    _CmsSysTrfRxPcktsFwdToMrouters_Type()
)
cmsSysTrfRxPcktsFwdToMrouters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMrouters.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMrouters.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsFwdToMrouters.setDescription("This object indicates the number of received packets forwarded to MRouters.")
_CmsSysTrfRxPcktsConsumed_Type = Counter32
_CmsSysTrfRxPcktsConsumed_Object = MibScalar
cmsSysTrfRxPcktsConsumed = _CmsSysTrfRxPcktsConsumed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 39),
    _CmsSysTrfRxPcktsConsumed_Type()
)
cmsSysTrfRxPcktsConsumed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsConsumed.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsConsumed.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxPcktsConsumed.setDescription("This object indicates the number of received packets consumed by the system.")
_CmsSysTrfRxErrors_Type = Counter32
_CmsSysTrfRxErrors_Object = MibScalar
cmsSysTrfRxErrors = _CmsSysTrfRxErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 40),
    _CmsSysTrfRxErrors_Type()
)
cmsSysTrfRxErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxErrors.setDescription("This object indicates the number of received packets with errors.")
_CmsSysTrfRxOther_Type = Counter32
_CmsSysTrfRxOther_Object = MibScalar
cmsSysTrfRxOther = _CmsSysTrfRxOther_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 41),
    _CmsSysTrfRxOther_Type()
)
cmsSysTrfRxOther.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfRxOther.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfRxOther.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfRxOther.setDescription("This object indicates the number of received packets not counted on the other rx counters on this table.")
_CmsSysTrfTxErrors_Type = Counter32
_CmsSysTrfTxErrors_Object = MibScalar
cmsSysTrfTxErrors = _CmsSysTrfTxErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 42),
    _CmsSysTrfTxErrors_Type()
)
cmsSysTrfTxErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysTrfTxErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysTrfTxErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysTrfTxErrors.setDescription("This object indicates the number of transmitted packets with errors.")
_CmsSysRxV3RepIsInclude_Type = Counter32
_CmsSysRxV3RepIsInclude_Object = MibScalar
cmsSysRxV3RepIsInclude = _CmsSysRxV3RepIsInclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 43),
    _CmsSysRxV3RepIsInclude_Type()
)
cmsSysRxV3RepIsInclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsInclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsInclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsInclude.setDescription("This object indicates the number of V3 reports of type 'include' received by the system.")
_CmsSysRxV3RepChangeToInclude_Type = Counter32
_CmsSysRxV3RepChangeToInclude_Object = MibScalar
cmsSysRxV3RepChangeToInclude = _CmsSysRxV3RepChangeToInclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 44),
    _CmsSysRxV3RepChangeToInclude_Type()
)
cmsSysRxV3RepChangeToInclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToInclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToInclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToInclude.setDescription("This object indicates the number of V3 reports of type 'change to include' received by the system.")
_CmsSysRxV3RepIsExclude_Type = Counter32
_CmsSysRxV3RepIsExclude_Object = MibScalar
cmsSysRxV3RepIsExclude = _CmsSysRxV3RepIsExclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 45),
    _CmsSysRxV3RepIsExclude_Type()
)
cmsSysRxV3RepIsExclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsExclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsExclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepIsExclude.setDescription("This object indicates the number of V3 reports of type 'exclude' received by the system.")
_CmsSysRxV3RepChangeToExclude_Type = Counter32
_CmsSysRxV3RepChangeToExclude_Object = MibScalar
cmsSysRxV3RepChangeToExclude = _CmsSysRxV3RepChangeToExclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 46),
    _CmsSysRxV3RepChangeToExclude_Type()
)
cmsSysRxV3RepChangeToExclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToExclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToExclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepChangeToExclude.setDescription("This object indicates the number of V3 reports of type 'change to exclude' received by the system.")
_CmsSysRxV3RepAllowNewSrc_Type = Counter32
_CmsSysRxV3RepAllowNewSrc_Object = MibScalar
cmsSysRxV3RepAllowNewSrc = _CmsSysRxV3RepAllowNewSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 47),
    _CmsSysRxV3RepAllowNewSrc_Type()
)
cmsSysRxV3RepAllowNewSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepAllowNewSrc.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepAllowNewSrc.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepAllowNewSrc.setDescription("This object indicates the number of V3 reports of type 'Allow New Source' received by the system.")
_CmsSysRxV3RepBlockOldSrc_Type = Counter32
_CmsSysRxV3RepBlockOldSrc_Object = MibScalar
cmsSysRxV3RepBlockOldSrc = _CmsSysRxV3RepBlockOldSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 4, 48),
    _CmsSysRxV3RepBlockOldSrc_Type()
)
cmsSysRxV3RepBlockOldSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsSysRxV3RepBlockOldSrc.setStatus("current")
if mibBuilder.loadTexts:
    cmsSysRxV3RepBlockOldSrc.setUnits("packets")
if mibBuilder.loadTexts:
    cmsSysRxV3RepBlockOldSrc.setDescription("This object indicates the number of V3 reports of type 'block old source' received by the system.")
_CmsPortStats_ObjectIdentity = ObjectIdentity
cmsPortStats = _CmsPortStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5)
)
_CmsStatsPortTrfTable_Object = MibTable
cmsStatsPortTrfTable = _CmsStatsPortTrfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cmsStatsPortTrfTable.setStatus("current")
if mibBuilder.loadTexts:
    cmsStatsPortTrfTable.setDescription("This table provides the IGMP/MLD snooping port traffic statistics. Each row contains traffic statistical data associated with a unique bridge domain port identified by the indexes. Conceptual rows can be seen by SNMP agents or NMS as containing statistical informations related to the indexes discovered on cbdBridgeDomainTable and cbdPortTable")
_CmsStatsPortTrfEntry_Object = MibTableRow
cmsStatsPortTrfEntry = _CmsStatsPortTrfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1)
)
cmsStatsPortTrfEntry.setIndexNames(
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortType"),
    (0, "CISCO-MLD-SNOOPING-MIB", "cmsPortId"),
)
if mibBuilder.loadTexts:
    cmsStatsPortTrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmsStatsPortTrfEntry.setDescription("A conceptual row in the cmsStatsPortTrfTable. There is an entry in this table for each port where IGMP/MLD snooping is configured on the system.")
_CmsStsPortTrfGeneralQueriesReceived_Type = Counter32
_CmsStsPortTrfGeneralQueriesReceived_Object = MibTableColumn
cmsStsPortTrfGeneralQueriesReceived = _CmsStsPortTrfGeneralQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 1),
    _CmsStsPortTrfGeneralQueriesReceived_Type()
)
cmsStsPortTrfGeneralQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReceived.setDescription("This object indicates the number of general queries received on the port identified by the indices")
_CmsStsPortTrfGeneralQueriesReinjected_Type = Counter32
_CmsStsPortTrfGeneralQueriesReinjected_Object = MibTableColumn
cmsStsPortTrfGeneralQueriesReinjected = _CmsStsPortTrfGeneralQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 2),
    _CmsStsPortTrfGeneralQueriesReinjected_Type()
)
cmsStsPortTrfGeneralQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesReinjected.setDescription("This object indicates the number of general queries re-injected on the port identified by the indices")
_CmsStsPortTrfGeneralQueriesGenerated_Type = Counter32
_CmsStsPortTrfGeneralQueriesGenerated_Object = MibTableColumn
cmsStsPortTrfGeneralQueriesGenerated = _CmsStsPortTrfGeneralQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 3),
    _CmsStsPortTrfGeneralQueriesGenerated_Type()
)
cmsStsPortTrfGeneralQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGeneralQueriesGenerated.setDescription("This object indicates the number of general queries generated on the port identified by the indices")
_CmsStsPortTrfGrpSpecificQueriesReceived_Type = Counter32
_CmsStsPortTrfGrpSpecificQueriesReceived_Object = MibTableColumn
cmsStsPortTrfGrpSpecificQueriesReceived = _CmsStsPortTrfGrpSpecificQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 4),
    _CmsStsPortTrfGrpSpecificQueriesReceived_Type()
)
cmsStsPortTrfGrpSpecificQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReceived.setDescription("This object indicates the number of group specific queries received on the port identified by the indices")
_CmsStsPortTrfGrpSpecificQueriesReinjected_Type = Counter32
_CmsStsPortTrfGrpSpecificQueriesReinjected_Object = MibTableColumn
cmsStsPortTrfGrpSpecificQueriesReinjected = _CmsStsPortTrfGrpSpecificQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 5),
    _CmsStsPortTrfGrpSpecificQueriesReinjected_Type()
)
cmsStsPortTrfGrpSpecificQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesReinjected.setDescription("This object indicates the number of group specific queries re-injected on the port identified by the indices")
_CmsStsPortTrfGrpSpecificQueriesGenerated_Type = Counter32
_CmsStsPortTrfGrpSpecificQueriesGenerated_Object = MibTableColumn
cmsStsPortTrfGrpSpecificQueriesGenerated = _CmsStsPortTrfGrpSpecificQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 6),
    _CmsStsPortTrfGrpSpecificQueriesGenerated_Type()
)
cmsStsPortTrfGrpSpecificQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGrpSpecificQueriesGenerated.setDescription("This object indicates the number of group specific queries generated on the port identified by the indices")
_CmsStsPortTrfGSSpecificQueriesReceived_Type = Counter32
_CmsStsPortTrfGSSpecificQueriesReceived_Object = MibTableColumn
cmsStsPortTrfGSSpecificQueriesReceived = _CmsStsPortTrfGSSpecificQueriesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 7),
    _CmsStsPortTrfGSSpecificQueriesReceived_Type()
)
cmsStsPortTrfGSSpecificQueriesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReceived.setDescription("This object indicates the number of group source specific queries received on the port identified by the indices")
_CmsStsPortTrfGSSpecificQueriesReinjected_Type = Counter32
_CmsStsPortTrfGSSpecificQueriesReinjected_Object = MibTableColumn
cmsStsPortTrfGSSpecificQueriesReinjected = _CmsStsPortTrfGSSpecificQueriesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 8),
    _CmsStsPortTrfGSSpecificQueriesReinjected_Type()
)
cmsStsPortTrfGSSpecificQueriesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesReinjected.setDescription("This object indicates the number of group source specific queries re-injected on the port identified by the indices")
_CmsStsPortTrfGSSpecificQueriesGenerated_Type = Counter32
_CmsStsPortTrfGSSpecificQueriesGenerated_Object = MibTableColumn
cmsStsPortTrfGSSpecificQueriesGenerated = _CmsStsPortTrfGSSpecificQueriesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 9),
    _CmsStsPortTrfGSSpecificQueriesGenerated_Type()
)
cmsStsPortTrfGSSpecificQueriesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGSSpecificQueriesGenerated.setDescription("This object indicates the number of group source specific queries generated on the port identified by the indices")
_CmsStsPortTrfV2ReportReceived_Type = Counter32
_CmsStsPortTrfV2ReportReceived_Object = MibTableColumn
cmsStsPortTrfV2ReportReceived = _CmsStsPortTrfV2ReportReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 10),
    _CmsStsPortTrfV2ReportReceived_Type()
)
cmsStsPortTrfV2ReportReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReceived.setDescription("This object indicates the number of V2 reports received on the port identified by the indices")
_CmsStsPortTrfV2ReportReinjected_Type = Counter32
_CmsStsPortTrfV2ReportReinjected_Object = MibTableColumn
cmsStsPortTrfV2ReportReinjected = _CmsStsPortTrfV2ReportReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 11),
    _CmsStsPortTrfV2ReportReinjected_Type()
)
cmsStsPortTrfV2ReportReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportReinjected.setDescription("This object indicates the number of V2 reports re-injected on the port identified by the indices")
_CmsStsPortTrfV2ReportGenerated_Type = Counter32
_CmsStsPortTrfV2ReportGenerated_Object = MibTableColumn
cmsStsPortTrfV2ReportGenerated = _CmsStsPortTrfV2ReportGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 12),
    _CmsStsPortTrfV2ReportGenerated_Type()
)
cmsStsPortTrfV2ReportGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV2ReportGenerated.setDescription("This object indicates the number of V2 reports generated on the port identified by the indices")
_CmsStsPortTrfV3ReportReceived_Type = Counter32
_CmsStsPortTrfV3ReportReceived_Object = MibTableColumn
cmsStsPortTrfV3ReportReceived = _CmsStsPortTrfV3ReportReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 13),
    _CmsStsPortTrfV3ReportReceived_Type()
)
cmsStsPortTrfV3ReportReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReceived.setDescription("This object indicates the number of V3 reports received on the port identified by the indices")
_CmsStsPortTrfV3ReportReinjected_Type = Counter32
_CmsStsPortTrfV3ReportReinjected_Object = MibTableColumn
cmsStsPortTrfV3ReportReinjected = _CmsStsPortTrfV3ReportReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 14),
    _CmsStsPortTrfV3ReportReinjected_Type()
)
cmsStsPortTrfV3ReportReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportReinjected.setDescription("This object indicates the number of V3 reports re-injected on the port identified by the indices")
_CmsStsPortTrfV3ReportGenerated_Type = Counter32
_CmsStsPortTrfV3ReportGenerated_Object = MibTableColumn
cmsStsPortTrfV3ReportGenerated = _CmsStsPortTrfV3ReportGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 15),
    _CmsStsPortTrfV3ReportGenerated_Type()
)
cmsStsPortTrfV3ReportGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfV3ReportGenerated.setDescription("This object indicates the number of V3 reports generated on the port identified by the indices")
_CmsStsPortTrfGlobalLeavesReceived_Type = Counter32
_CmsStsPortTrfGlobalLeavesReceived_Object = MibTableColumn
cmsStsPortTrfGlobalLeavesReceived = _CmsStsPortTrfGlobalLeavesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 16),
    _CmsStsPortTrfGlobalLeavesReceived_Type()
)
cmsStsPortTrfGlobalLeavesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReceived.setDescription("This object indicates the number of global leaves received on the port identified by the indices")
_CmsStsPortTrfGlobalLeavesReinjected_Type = Counter32
_CmsStsPortTrfGlobalLeavesReinjected_Object = MibTableColumn
cmsStsPortTrfGlobalLeavesReinjected = _CmsStsPortTrfGlobalLeavesReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 17),
    _CmsStsPortTrfGlobalLeavesReinjected_Type()
)
cmsStsPortTrfGlobalLeavesReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesReinjected.setDescription("This object indicates the number of global leaves re-injected on the port identified by the indices")
_CmsStsPortTrfGlobalLeavesGenerated_Type = Counter32
_CmsStsPortTrfGlobalLeavesGenerated_Object = MibTableColumn
cmsStsPortTrfGlobalLeavesGenerated = _CmsStsPortTrfGlobalLeavesGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 18),
    _CmsStsPortTrfGlobalLeavesGenerated_Type()
)
cmsStsPortTrfGlobalLeavesGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfGlobalLeavesGenerated.setDescription("This object indicates the number of global leaves generated on the port identified by the indices")
_CmsStsPortTrfPIMHellosReceived_Type = Counter32
_CmsStsPortTrfPIMHellosReceived_Object = MibTableColumn
cmsStsPortTrfPIMHellosReceived = _CmsStsPortTrfPIMHellosReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 19),
    _CmsStsPortTrfPIMHellosReceived_Type()
)
cmsStsPortTrfPIMHellosReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReceived.setDescription("This object indicates the number of PIM hellos received on the port identified by the indices")
_CmsStsPortTrfPIMHellosReinjected_Type = Counter32
_CmsStsPortTrfPIMHellosReinjected_Object = MibTableColumn
cmsStsPortTrfPIMHellosReinjected = _CmsStsPortTrfPIMHellosReinjected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 20),
    _CmsStsPortTrfPIMHellosReinjected_Type()
)
cmsStsPortTrfPIMHellosReinjected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReinjected.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReinjected.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosReinjected.setDescription("This object indicates the number of PIM hellos re-injected on the port identified by the indices")
_CmsStsPortTrfPIMHellosGenerated_Type = Counter32
_CmsStsPortTrfPIMHellosGenerated_Object = MibTableColumn
cmsStsPortTrfPIMHellosGenerated = _CmsStsPortTrfPIMHellosGenerated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 21),
    _CmsStsPortTrfPIMHellosGenerated_Type()
)
cmsStsPortTrfPIMHellosGenerated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosGenerated.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosGenerated.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfPIMHellosGenerated.setDescription("This object indicates the number of PIM hellos generated on the port identified by the indices")
_CmsStsPortTrfRxPcktsFlooded_Type = Counter32
_CmsStsPortTrfRxPcktsFlooded_Object = MibTableColumn
cmsStsPortTrfRxPcktsFlooded = _CmsStsPortTrfRxPcktsFlooded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 22),
    _CmsStsPortTrfRxPcktsFlooded_Type()
)
cmsStsPortTrfRxPcktsFlooded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFlooded.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFlooded.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFlooded.setDescription("This object indicates the number of received packets flooded on the port identified by the indices")
_CmsStsPortTrfRxPcktsFwdToMembers_Type = Counter32
_CmsStsPortTrfRxPcktsFwdToMembers_Object = MibTableColumn
cmsStsPortTrfRxPcktsFwdToMembers = _CmsStsPortTrfRxPcktsFwdToMembers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 23),
    _CmsStsPortTrfRxPcktsFwdToMembers_Type()
)
cmsStsPortTrfRxPcktsFwdToMembers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMembers.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMembers.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMembers.setDescription("This object indicates the number of received packets forwarded to members on the port identified by the indices")
_CmsStsPortTrfRxPcktsFwdToMrouters_Type = Counter32
_CmsStsPortTrfRxPcktsFwdToMrouters_Object = MibTableColumn
cmsStsPortTrfRxPcktsFwdToMrouters = _CmsStsPortTrfRxPcktsFwdToMrouters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 24),
    _CmsStsPortTrfRxPcktsFwdToMrouters_Type()
)
cmsStsPortTrfRxPcktsFwdToMrouters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMrouters.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMrouters.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsFwdToMrouters.setDescription("This object indicates the number of received packets forwarded to MRouters on the port identified by the indices")
_CmsStsPortTrfRxPcktsConsumed_Type = Counter32
_CmsStsPortTrfRxPcktsConsumed_Object = MibTableColumn
cmsStsPortTrfRxPcktsConsumed = _CmsStsPortTrfRxPcktsConsumed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 25),
    _CmsStsPortTrfRxPcktsConsumed_Type()
)
cmsStsPortTrfRxPcktsConsumed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsConsumed.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsConsumed.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxPcktsConsumed.setDescription("This object indicates the number of received packets consumed on the port identified by the indices")
_CmsStsPortTrfRxErrors_Type = Counter32
_CmsStsPortTrfRxErrors_Object = MibTableColumn
cmsStsPortTrfRxErrors = _CmsStsPortTrfRxErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 26),
    _CmsStsPortTrfRxErrors_Type()
)
cmsStsPortTrfRxErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxErrors.setDescription("This object indicates the number of received packets with errors on the port identified by the indices")
_CmsStsPortTrfRxOther_Type = Counter32
_CmsStsPortTrfRxOther_Object = MibTableColumn
cmsStsPortTrfRxOther = _CmsStsPortTrfRxOther_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 27),
    _CmsStsPortTrfRxOther_Type()
)
cmsStsPortTrfRxOther.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxOther.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxOther.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfRxOther.setDescription("This object indicates the number of received packets on the port identified by the indices and not counted on the others receive counters")
_CmsStsPortTrfTxErrors_Type = Counter32
_CmsStsPortTrfTxErrors_Object = MibTableColumn
cmsStsPortTrfTxErrors = _CmsStsPortTrfTxErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 28),
    _CmsStsPortTrfTxErrors_Type()
)
cmsStsPortTrfTxErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortTrfTxErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortTrfTxErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortTrfTxErrors.setDescription("This object indicates the number of transmitted packets with errors on the port identified by the indices")
_CmsStsPortRxV3RepIsInclude_Type = Counter32
_CmsStsPortRxV3RepIsInclude_Object = MibTableColumn
cmsStsPortRxV3RepIsInclude = _CmsStsPortRxV3RepIsInclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 29),
    _CmsStsPortRxV3RepIsInclude_Type()
)
cmsStsPortRxV3RepIsInclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsInclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsInclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsInclude.setDescription("This object indicates the number of V3 reports of type 'include' received on the port identified by the indices")
_CmsStsPortRxV3RepChangeToInclude_Type = Counter32
_CmsStsPortRxV3RepChangeToInclude_Object = MibTableColumn
cmsStsPortRxV3RepChangeToInclude = _CmsStsPortRxV3RepChangeToInclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 30),
    _CmsStsPortRxV3RepChangeToInclude_Type()
)
cmsStsPortRxV3RepChangeToInclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToInclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToInclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToInclude.setDescription("This object indicates the number of V3 reports of type 'change to include' received on the port identified by the indices")
_CmsStsPortRxV3RepIsExclude_Type = Counter32
_CmsStsPortRxV3RepIsExclude_Object = MibTableColumn
cmsStsPortRxV3RepIsExclude = _CmsStsPortRxV3RepIsExclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 31),
    _CmsStsPortRxV3RepIsExclude_Type()
)
cmsStsPortRxV3RepIsExclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsExclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsExclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepIsExclude.setDescription("This object indicates the number of V3 reports of type 'exclude' received on the port identified by the indices")
_CmsStsPortRxV3RepChangeToExclude_Type = Counter32
_CmsStsPortRxV3RepChangeToExclude_Object = MibTableColumn
cmsStsPortRxV3RepChangeToExclude = _CmsStsPortRxV3RepChangeToExclude_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 32),
    _CmsStsPortRxV3RepChangeToExclude_Type()
)
cmsStsPortRxV3RepChangeToExclude.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToExclude.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToExclude.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepChangeToExclude.setDescription("This object indicates the number of V3 reports of type 'change to exclude' received on the port identified by the indices")
_CmsStsPortRxV3RepAllowNewSrc_Type = Counter32
_CmsStsPortRxV3RepAllowNewSrc_Object = MibTableColumn
cmsStsPortRxV3RepAllowNewSrc = _CmsStsPortRxV3RepAllowNewSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 33),
    _CmsStsPortRxV3RepAllowNewSrc_Type()
)
cmsStsPortRxV3RepAllowNewSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepAllowNewSrc.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepAllowNewSrc.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepAllowNewSrc.setDescription("This object indicates the number of V3 reports of type 'allow new source' received on the port identified by the indices")
_CmsStsPortRxV3RepBlockOldSrc_Type = Counter32
_CmsStsPortRxV3RepBlockOldSrc_Object = MibTableColumn
cmsStsPortRxV3RepBlockOldSrc = _CmsStsPortRxV3RepBlockOldSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 34),
    _CmsStsPortRxV3RepBlockOldSrc_Type()
)
cmsStsPortRxV3RepBlockOldSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepBlockOldSrc.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepBlockOldSrc.setUnits("packets")
if mibBuilder.loadTexts:
    cmsStsPortRxV3RepBlockOldSrc.setDescription("This object indicates the number of V3 reports of type 'block old source' received on the port identified by the indices")
_CmsStsPortGrps_Type = Counter32
_CmsStsPortGrps_Object = MibTableColumn
cmsStsPortGrps = _CmsStsPortGrps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 35),
    _CmsStsPortGrps_Type()
)
cmsStsPortGrps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortGrps.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortGrps.setUnits("groups")
if mibBuilder.loadTexts:
    cmsStsPortGrps.setDescription("This object indicates the number of groups associated with the port identified by the indices")
_CmsStsPortSGs_Type = Counter32
_CmsStsPortSGs_Object = MibTableColumn
cmsStsPortSGs = _CmsStsPortSGs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 1, 5, 1, 1, 36),
    _CmsStsPortSGs_Type()
)
cmsStsPortSGs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmsStsPortSGs.setStatus("current")
if mibBuilder.loadTexts:
    cmsStsPortSGs.setUnits("sources")
if mibBuilder.loadTexts:
    cmsStsPortSGs.setDescription("This object indicates the number of sources associated with the port identified by the indices")
_CiscoMldSnoopingMIBConform_ObjectIdentity = ObjectIdentity
ciscoMldSnoopingMIBConform = _CiscoMldSnoopingMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2)
)
_CiscoMldSnoopingMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoMldSnoopingMIBCompliances = _CiscoMldSnoopingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 1)
)
_CiscoMldSnoopingMIBGroups_ObjectIdentity = ObjectIdentity
ciscoMldSnoopingMIBGroups = _CiscoMldSnoopingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2)
)

# Managed Objects groups

ciscoMldSnoopingMIBConfigMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2, 1)
)
ciscoMldSnoopingMIBConfigMainObjectGroup.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "cmsProfileInternalQuerier"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileSuppressReport"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileRouterGuard"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileStaticMRouter"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileImmediateLeave"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsConfigSystemProfileName"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsConfigPortProfileName"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBConfigMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBConfigMainObjectGroup.setDescription("A collections of objects representing the main configuration elements of CISCO-MLD-SNOOPING-MIB.")

ciscoMldSnoopingMIBConfigDetailedObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2, 2)
)
ciscoMldSnoopingMIBConfigDetailedObjectGroup.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "cmsProfileSnoopMinVersion"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileStatus"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileStorageType"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIPAddress"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileRobustnessVariable"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileLastMemberQueryCount"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileLastMemberQueryInterval"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileUnsolicitedReportTimer"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileFloodQueryCount"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileQuerySolicit"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileTTLCheck"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileRouterAlertCheck"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierMaxRespTime"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierQueryInterval"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierTCNQueryCount"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierTCNQueryInterval"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierExpiry"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIntQuerierVersion"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsProfileIPAddrType"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsConfigPortStatus"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsConfigPortStorageType"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBConfigDetailedObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBConfigDetailedObjectGroup.setDescription("A collections of objects representing the detailed configuration elements of CISCO-MLD-SNOOPING-MIB.")

ciscoMldSnoopingMIBInfoMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2, 3)
)
ciscoMldSnoopingMIBInfoMainObjectGroup.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoGroupFilter"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoExpiry"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsMcastInfoFlag"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierPortId"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierVersion"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierQueryInterval"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierRobustness"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierMaxRespTime"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierTimeSinceLastGQuery"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsMRouterType"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierIPAddr"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierIPAddrType"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsQuerierPortType"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBInfoMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBInfoMainObjectGroup.setDescription("A collections of objects representing the main operational elements of CISCO-MLD-SNOOPING-MIB.")

ciscoMldSnoopingMIBStatsMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2, 4)
)
ciscoMldSnoopingMIBStatsMainObjectGroup.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGeneralQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGeneralQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGeneralQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGlobalLeavesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGlobalLeavesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGlobalLeavesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfPIMHellosReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfPIMHellosReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfPIMHellosGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxErrors"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfTxErrors"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV2ReportReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV2ReportReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV2ReportGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV3ReportReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV3ReportReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfV3ReportGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxErrors"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfTxErrors"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepIsInclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepChangeToInclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepIsExclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepChangeToExclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepAllowNewSrc"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysRxV3RepBlockOldSrc"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepIsInclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepChangeToInclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepIsExclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepChangeToExclude"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepAllowNewSrc"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortRxV3RepBlockOldSrc"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortGrps"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortSGs"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBStatsMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBStatsMainObjectGroup.setDescription("A collections of objects representing the main statistical elements of CISCO-MLD-SNOOPING-MIB.")

ciscoMldSnoopingMIBStatsDetailedObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 2, 5)
)
ciscoMldSnoopingMIBStatsDetailedObjectGroup.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGrpSpecificQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGrpSpecificQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGrpSpecificQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGSSpecificQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGSSpecificQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfGSSpecificQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV2ReportReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV2ReportReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV2ReportGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV3ReportReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV3ReportReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfV3ReportGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxPcktsFlooded"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxPcktsFwdToMembers"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxPcktsFwdToMrouters"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxPcktsConsumed"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysTrfRxOther"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGeneralQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGeneralQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGeneralQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGrpSpecificQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGrpSpecificQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGrpSpecificQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGSSpecificQueriesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGSSpecificQueriesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGSSpecificQueriesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGlobalLeavesReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGlobalLeavesReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfGlobalLeavesGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfPIMHellosReceived"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfPIMHellosReinjected"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfPIMHellosGenerated"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxPcktsFlooded"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxPcktsFwdToMembers"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxPcktsFwdToMrouters"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxPcktsConsumed"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsStsPortTrfRxOther"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueries"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueriesWhenDisabled"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueriesAsQuerier"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueriesAsNonQuerier"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueriesAsWinner"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGeneralQueriesAsLoser"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGlobalLeaves"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGlobalLeavesWhenDisabled"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGlobalLeavsAsNonQuerier"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxGlobalLeavesIgnored"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxPimEnabledNotifications"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxPimDisabledNotifications"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierRxLocalQuerySolicitations"),
        ("CISCO-MLD-SNOOPING-MIB", "cmsSysIntQuerierTxGeneralQueries"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBStatsDetailedObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBStatsDetailedObjectGroup.setDescription("A collections of objects representing the detailed statistical elements of CISCO-MLD-SNOOPING-MIB.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoMldSnoopingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 721, 2, 1, 1)
)
ciscoMldSnoopingMIBCompliance.setObjects(
      *(("CISCO-MLD-SNOOPING-MIB", "ciscoMldSnoopingMIBConfigMainObjectGroup"),
        ("CISCO-MLD-SNOOPING-MIB", "ciscoMldSnoopingMIBInfoMainObjectGroup"),
        ("CISCO-MLD-SNOOPING-MIB", "ciscoMldSnoopingMIBStatsMainObjectGroup"),
        ("CISCO-MLD-SNOOPING-MIB", "ciscoMldSnoopingMIBConfigDetailedObjectGroup"),
        ("CISCO-MLD-SNOOPING-MIB", "ciscoMldSnoopingMIBStatsDetailedObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMldSnoopingMIBCompliance.setDescription("The basic implementation requirements for agents that support the CISCO-MLD-SNOOPING-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MLD-SNOOPING-MIB",
    **{"CiscoMldPortType": CiscoMldPortType,
       "CiscoMldPortIdentifier": CiscoMldPortIdentifier,
       "CiscoMldPortInterface": CiscoMldPortInterface,
       "CiscoMldPortPseudowire": CiscoMldPortPseudowire,
       "CiscoMldSnoopingVersion": CiscoMldSnoopingVersion,
       "ciscoMldSnoopingMIB": ciscoMldSnoopingMIB,
       "ciscoMldSnoopingMIBNotifs": ciscoMldSnoopingMIBNotifs,
       "ciscoMldSnoopingMIBObjects": ciscoMldSnoopingMIBObjects,
       "cmsConfiguration": cmsConfiguration,
       "cmsProfileTable": cmsProfileTable,
       "cmsProfileEntry": cmsProfileEntry,
       "cmsProfileName": cmsProfileName,
       "cmsProfileStatus": cmsProfileStatus,
       "cmsProfileStorageType": cmsProfileStorageType,
       "cmsProfileSnoopMinVersion": cmsProfileSnoopMinVersion,
       "cmsProfileIPAddrType": cmsProfileIPAddrType,
       "cmsProfileIPAddress": cmsProfileIPAddress,
       "cmsProfileRobustnessVariable": cmsProfileRobustnessVariable,
       "cmsProfileInternalQuerier": cmsProfileInternalQuerier,
       "cmsProfileLastMemberQueryCount": cmsProfileLastMemberQueryCount,
       "cmsProfileLastMemberQueryInterval": cmsProfileLastMemberQueryInterval,
       "cmsProfileSuppressReport": cmsProfileSuppressReport,
       "cmsProfileUnsolicitedReportTimer": cmsProfileUnsolicitedReportTimer,
       "cmsProfileFloodQueryCount": cmsProfileFloodQueryCount,
       "cmsProfileQuerySolicit": cmsProfileQuerySolicit,
       "cmsProfileTTLCheck": cmsProfileTTLCheck,
       "cmsProfileRouterAlertCheck": cmsProfileRouterAlertCheck,
       "cmsProfileIntQuerierMaxRespTime": cmsProfileIntQuerierMaxRespTime,
       "cmsProfileIntQuerierQueryInterval": cmsProfileIntQuerierQueryInterval,
       "cmsProfileIntQuerierTCNQueryCount": cmsProfileIntQuerierTCNQueryCount,
       "cmsProfileIntQuerierTCNQueryInterval": cmsProfileIntQuerierTCNQueryInterval,
       "cmsProfileIntQuerierExpiry": cmsProfileIntQuerierExpiry,
       "cmsProfileIntQuerierVersion": cmsProfileIntQuerierVersion,
       "cmsProfileRouterGuard": cmsProfileRouterGuard,
       "cmsProfileStaticMRouter": cmsProfileStaticMRouter,
       "cmsProfileImmediateLeave": cmsProfileImmediateLeave,
       "cmsConfigPortTable": cmsConfigPortTable,
       "cmsConfigPortEntry": cmsConfigPortEntry,
       "cmsPortType": cmsPortType,
       "cmsPortId": cmsPortId,
       "cmsConfigPortStatus": cmsConfigPortStatus,
       "cmsConfigPortStorageType": cmsConfigPortStorageType,
       "cmsConfigPortProfileName": cmsConfigPortProfileName,
       "cmsConfigSystemProfileName": cmsConfigSystemProfileName,
       "cmsSystemInfo": cmsSystemInfo,
       "cmsOperInfo": cmsOperInfo,
       "cmsQuerierIPAddrType": cmsQuerierIPAddrType,
       "cmsQuerierIPAddr": cmsQuerierIPAddr,
       "cmsQuerierPortType": cmsQuerierPortType,
       "cmsQuerierPortId": cmsQuerierPortId,
       "cmsQuerierVersion": cmsQuerierVersion,
       "cmsQuerierQueryInterval": cmsQuerierQueryInterval,
       "cmsQuerierRobustness": cmsQuerierRobustness,
       "cmsQuerierMaxRespTime": cmsQuerierMaxRespTime,
       "cmsQuerierTimeSinceLastGQuery": cmsQuerierTimeSinceLastGQuery,
       "cmsMcastInfoTable": cmsMcastInfoTable,
       "cmsMcastInfoEntry": cmsMcastInfoEntry,
       "cmsMcastInfoGroupAddrType": cmsMcastInfoGroupAddrType,
       "cmsMcastInfoGroupAddr": cmsMcastInfoGroupAddr,
       "cmsMcastInfoSourceAddr": cmsMcastInfoSourceAddr,
       "cmsMcastInfoGroupFilter": cmsMcastInfoGroupFilter,
       "cmsMcastInfoExpiry": cmsMcastInfoExpiry,
       "cmsMcastInfoFlag": cmsMcastInfoFlag,
       "cmsMRouterPortInfoTable": cmsMRouterPortInfoTable,
       "cmsMRouterPortInfoEntry": cmsMRouterPortInfoEntry,
       "cmsMRouterType": cmsMRouterType,
       "cmsSystemStats": cmsSystemStats,
       "cmsSysIntQuerierRxGeneralQueries": cmsSysIntQuerierRxGeneralQueries,
       "cmsSysIntQuerierRxGeneralQueriesWhenDisabled": cmsSysIntQuerierRxGeneralQueriesWhenDisabled,
       "cmsSysIntQuerierRxGeneralQueriesAsQuerier": cmsSysIntQuerierRxGeneralQueriesAsQuerier,
       "cmsSysIntQuerierRxGeneralQueriesAsNonQuerier": cmsSysIntQuerierRxGeneralQueriesAsNonQuerier,
       "cmsSysIntQuerierRxGeneralQueriesAsWinner": cmsSysIntQuerierRxGeneralQueriesAsWinner,
       "cmsSysIntQuerierRxGeneralQueriesAsLoser": cmsSysIntQuerierRxGeneralQueriesAsLoser,
       "cmsSysIntQuerierRxGlobalLeaves": cmsSysIntQuerierRxGlobalLeaves,
       "cmsSysIntQuerierRxGlobalLeavesWhenDisabled": cmsSysIntQuerierRxGlobalLeavesWhenDisabled,
       "cmsSysIntQuerierRxGlobalLeavsAsNonQuerier": cmsSysIntQuerierRxGlobalLeavsAsNonQuerier,
       "cmsSysIntQuerierRxGlobalLeavesIgnored": cmsSysIntQuerierRxGlobalLeavesIgnored,
       "cmsSysIntQuerierRxPimEnabledNotifications": cmsSysIntQuerierRxPimEnabledNotifications,
       "cmsSysIntQuerierRxPimDisabledNotifications": cmsSysIntQuerierRxPimDisabledNotifications,
       "cmsSysIntQuerierRxLocalQuerySolicitations": cmsSysIntQuerierRxLocalQuerySolicitations,
       "cmsSysIntQuerierTxGeneralQueries": cmsSysIntQuerierTxGeneralQueries,
       "cmsSysTrfGeneralQueriesReceived": cmsSysTrfGeneralQueriesReceived,
       "cmsSysTrfGeneralQueriesReinjected": cmsSysTrfGeneralQueriesReinjected,
       "cmsSysTrfGeneralQueriesGenerated": cmsSysTrfGeneralQueriesGenerated,
       "cmsSysTrfGrpSpecificQueriesReceived": cmsSysTrfGrpSpecificQueriesReceived,
       "cmsSysTrfGrpSpecificQueriesReinjected": cmsSysTrfGrpSpecificQueriesReinjected,
       "cmsSysTrfGrpSpecificQueriesGenerated": cmsSysTrfGrpSpecificQueriesGenerated,
       "cmsSysTrfGSSpecificQueriesReceived": cmsSysTrfGSSpecificQueriesReceived,
       "cmsSysTrfGSSpecificQueriesReinjected": cmsSysTrfGSSpecificQueriesReinjected,
       "cmsSysTrfGSSpecificQueriesGenerated": cmsSysTrfGSSpecificQueriesGenerated,
       "cmsSysTrfV2ReportReceived": cmsSysTrfV2ReportReceived,
       "cmsSysTrfV2ReportReinjected": cmsSysTrfV2ReportReinjected,
       "cmsSysTrfV2ReportGenerated": cmsSysTrfV2ReportGenerated,
       "cmsSysTrfV3ReportReceived": cmsSysTrfV3ReportReceived,
       "cmsSysTrfV3ReportReinjected": cmsSysTrfV3ReportReinjected,
       "cmsSysTrfV3ReportGenerated": cmsSysTrfV3ReportGenerated,
       "cmsSysTrfGlobalLeavesReceived": cmsSysTrfGlobalLeavesReceived,
       "cmsSysTrfGlobalLeavesReinjected": cmsSysTrfGlobalLeavesReinjected,
       "cmsSysTrfGlobalLeavesGenerated": cmsSysTrfGlobalLeavesGenerated,
       "cmsSysTrfPIMHellosReceived": cmsSysTrfPIMHellosReceived,
       "cmsSysTrfPIMHellosReinjected": cmsSysTrfPIMHellosReinjected,
       "cmsSysTrfPIMHellosGenerated": cmsSysTrfPIMHellosGenerated,
       "cmsSysTrfRxPcktsFlooded": cmsSysTrfRxPcktsFlooded,
       "cmsSysTrfRxPcktsFwdToMembers": cmsSysTrfRxPcktsFwdToMembers,
       "cmsSysTrfRxPcktsFwdToMrouters": cmsSysTrfRxPcktsFwdToMrouters,
       "cmsSysTrfRxPcktsConsumed": cmsSysTrfRxPcktsConsumed,
       "cmsSysTrfRxErrors": cmsSysTrfRxErrors,
       "cmsSysTrfRxOther": cmsSysTrfRxOther,
       "cmsSysTrfTxErrors": cmsSysTrfTxErrors,
       "cmsSysRxV3RepIsInclude": cmsSysRxV3RepIsInclude,
       "cmsSysRxV3RepChangeToInclude": cmsSysRxV3RepChangeToInclude,
       "cmsSysRxV3RepIsExclude": cmsSysRxV3RepIsExclude,
       "cmsSysRxV3RepChangeToExclude": cmsSysRxV3RepChangeToExclude,
       "cmsSysRxV3RepAllowNewSrc": cmsSysRxV3RepAllowNewSrc,
       "cmsSysRxV3RepBlockOldSrc": cmsSysRxV3RepBlockOldSrc,
       "cmsPortStats": cmsPortStats,
       "cmsStatsPortTrfTable": cmsStatsPortTrfTable,
       "cmsStatsPortTrfEntry": cmsStatsPortTrfEntry,
       "cmsStsPortTrfGeneralQueriesReceived": cmsStsPortTrfGeneralQueriesReceived,
       "cmsStsPortTrfGeneralQueriesReinjected": cmsStsPortTrfGeneralQueriesReinjected,
       "cmsStsPortTrfGeneralQueriesGenerated": cmsStsPortTrfGeneralQueriesGenerated,
       "cmsStsPortTrfGrpSpecificQueriesReceived": cmsStsPortTrfGrpSpecificQueriesReceived,
       "cmsStsPortTrfGrpSpecificQueriesReinjected": cmsStsPortTrfGrpSpecificQueriesReinjected,
       "cmsStsPortTrfGrpSpecificQueriesGenerated": cmsStsPortTrfGrpSpecificQueriesGenerated,
       "cmsStsPortTrfGSSpecificQueriesReceived": cmsStsPortTrfGSSpecificQueriesReceived,
       "cmsStsPortTrfGSSpecificQueriesReinjected": cmsStsPortTrfGSSpecificQueriesReinjected,
       "cmsStsPortTrfGSSpecificQueriesGenerated": cmsStsPortTrfGSSpecificQueriesGenerated,
       "cmsStsPortTrfV2ReportReceived": cmsStsPortTrfV2ReportReceived,
       "cmsStsPortTrfV2ReportReinjected": cmsStsPortTrfV2ReportReinjected,
       "cmsStsPortTrfV2ReportGenerated": cmsStsPortTrfV2ReportGenerated,
       "cmsStsPortTrfV3ReportReceived": cmsStsPortTrfV3ReportReceived,
       "cmsStsPortTrfV3ReportReinjected": cmsStsPortTrfV3ReportReinjected,
       "cmsStsPortTrfV3ReportGenerated": cmsStsPortTrfV3ReportGenerated,
       "cmsStsPortTrfGlobalLeavesReceived": cmsStsPortTrfGlobalLeavesReceived,
       "cmsStsPortTrfGlobalLeavesReinjected": cmsStsPortTrfGlobalLeavesReinjected,
       "cmsStsPortTrfGlobalLeavesGenerated": cmsStsPortTrfGlobalLeavesGenerated,
       "cmsStsPortTrfPIMHellosReceived": cmsStsPortTrfPIMHellosReceived,
       "cmsStsPortTrfPIMHellosReinjected": cmsStsPortTrfPIMHellosReinjected,
       "cmsStsPortTrfPIMHellosGenerated": cmsStsPortTrfPIMHellosGenerated,
       "cmsStsPortTrfRxPcktsFlooded": cmsStsPortTrfRxPcktsFlooded,
       "cmsStsPortTrfRxPcktsFwdToMembers": cmsStsPortTrfRxPcktsFwdToMembers,
       "cmsStsPortTrfRxPcktsFwdToMrouters": cmsStsPortTrfRxPcktsFwdToMrouters,
       "cmsStsPortTrfRxPcktsConsumed": cmsStsPortTrfRxPcktsConsumed,
       "cmsStsPortTrfRxErrors": cmsStsPortTrfRxErrors,
       "cmsStsPortTrfRxOther": cmsStsPortTrfRxOther,
       "cmsStsPortTrfTxErrors": cmsStsPortTrfTxErrors,
       "cmsStsPortRxV3RepIsInclude": cmsStsPortRxV3RepIsInclude,
       "cmsStsPortRxV3RepChangeToInclude": cmsStsPortRxV3RepChangeToInclude,
       "cmsStsPortRxV3RepIsExclude": cmsStsPortRxV3RepIsExclude,
       "cmsStsPortRxV3RepChangeToExclude": cmsStsPortRxV3RepChangeToExclude,
       "cmsStsPortRxV3RepAllowNewSrc": cmsStsPortRxV3RepAllowNewSrc,
       "cmsStsPortRxV3RepBlockOldSrc": cmsStsPortRxV3RepBlockOldSrc,
       "cmsStsPortGrps": cmsStsPortGrps,
       "cmsStsPortSGs": cmsStsPortSGs,
       "ciscoMldSnoopingMIBConform": ciscoMldSnoopingMIBConform,
       "ciscoMldSnoopingMIBCompliances": ciscoMldSnoopingMIBCompliances,
       "ciscoMldSnoopingMIBCompliance": ciscoMldSnoopingMIBCompliance,
       "ciscoMldSnoopingMIBGroups": ciscoMldSnoopingMIBGroups,
       "ciscoMldSnoopingMIBConfigMainObjectGroup": ciscoMldSnoopingMIBConfigMainObjectGroup,
       "ciscoMldSnoopingMIBConfigDetailedObjectGroup": ciscoMldSnoopingMIBConfigDetailedObjectGroup,
       "ciscoMldSnoopingMIBInfoMainObjectGroup": ciscoMldSnoopingMIBInfoMainObjectGroup,
       "ciscoMldSnoopingMIBStatsMainObjectGroup": ciscoMldSnoopingMIBStatsMainObjectGroup,
       "ciscoMldSnoopingMIBStatsDetailedObjectGroup": ciscoMldSnoopingMIBStatsDetailedObjectGroup}
)
