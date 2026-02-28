# SNMP MIB module (CISCO-IPSLA-AUTOMEASURE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSLA-AUTOMEASURE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:55 2026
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

(IpSlaOperType,
 IpSlaReactVar) = mibBuilder.importSymbols(
    "CISCO-IPSLA-TC-MIB",
    "IpSlaOperType",
    "IpSlaReactVar")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

ciscoIpSlaAutoMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633)
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIB.setRevisions(
        ("2007-06-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIB.setLastUpdated("200706130000Z")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIB.setContactInfo("Cisco Systems, Inc. Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553 NETS Email: cs-ipsla@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIB.setDescription("This module defines the MIB for IP SLA Automation. IP SLA Automation consists of the following: 1. Use of grouping - Group is an aggregation of operations sharing the same type, for example UDP jitter type, with common characteristics like frequency, interval etc. Groups are formed by policies dictated either per customer, or by service level or any other requirements. So, for example, there could be separate groups for customers named Customer A, Customer B etc, or service levels named Gold-service, Silver-service etc. A single group will contain one and only one IP SLA operation definition or reference a single template. 2. Use of templates - It has been observed that operations can be configured quickly if the variants such as IP address and ports can be configured separately and then combined with a template consisting of invariants. This allows for re-use of the invariant template with various combinations of destination addresses and ports, the benefits for which are multiplied when considering groupings. 3. Auto operations - With this feature the software will try to automatically kickstart operations by making intelligent assumptions. For example, if no specific operation is referenced by the group configuration then an ICMP jitter operation is assumed by default.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpSlaAutoMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpSlaAutoMIBNotifs = _CiscoIpSlaAutoMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 0)
)
_CiscoIpSlaAutoMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpSlaAutoMIBObjects = _CiscoIpSlaAutoMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1)
)
_CipslaAutoGroupTable_Object = MibTable
cipslaAutoGroupTable = _CipslaAutoGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1)
)
if mibBuilder.loadTexts:
    cipslaAutoGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupTable.setDescription("A table that contains IP SLA auto measure group definitions.")
_CipslaAutoGroupEntry_Object = MibTableRow
cipslaAutoGroupEntry = _CipslaAutoGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1)
)
cipslaAutoGroupEntry.setIndexNames(
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupName"),
)
if mibBuilder.loadTexts:
    cipslaAutoGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupEntry.setDescription("An entry containing the configurations for a particular auto measure group.")


class _CipslaAutoGroupName_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipslaAutoGroupName_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupName_Object = MibTableColumn
cipslaAutoGroupName = _CipslaAutoGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 1),
    _CipslaAutoGroupName_Type()
)
cipslaAutoGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupName.setDescription("A group name which is used by a management application to identify the group.")


class _CipslaAutoGroupDescription_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupDescription based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CipslaAutoGroupDescription_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupDescription_Object = MibTableColumn
cipslaAutoGroupDescription = _CipslaAutoGroupDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 2),
    _CipslaAutoGroupDescription_Type()
)
cipslaAutoGroupDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupDescription.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDescription.setDescription("This field is used to provide description for the group.")


class _CipslaAutoGroupDestinationName_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupDestinationName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CipslaAutoGroupDestinationName_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupDestinationName_Object = MibTableColumn
cipslaAutoGroupDestinationName = _CipslaAutoGroupDestinationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 3),
    _CipslaAutoGroupDestinationName_Type()
)
cipslaAutoGroupDestinationName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestinationName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestinationName.setDescription("This object refers to the cipslaAutoGroupDestName in cipslaAutoGroupDestTable. If the name entered is not present in cipslaAutoGroupDestTable, then when group is scheduled, no ip sla operations will be created.")


class _CipslaAutoGroupADDestPort_Type(InetPortNumber):
    """Custom type cipslaAutoGroupADDestPort based on InetPortNumber"""
    defaultValue = 0


_CipslaAutoGroupADDestPort_Type.__name__ = "InetPortNumber"
_CipslaAutoGroupADDestPort_Object = MibTableColumn
cipslaAutoGroupADDestPort = _CipslaAutoGroupADDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 4),
    _CipslaAutoGroupADDestPort_Type()
)
cipslaAutoGroupADDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupADDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupADDestPort.setDescription("This object represents the destination port number for auto discovery use.")


class _CipslaAutoGroupOperTemplateName_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupOperTemplateName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CipslaAutoGroupOperTemplateName_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupOperTemplateName_Object = MibTableColumn
cipslaAutoGroupOperTemplateName = _CipslaAutoGroupOperTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 5),
    _CipslaAutoGroupOperTemplateName_Type()
)
cipslaAutoGroupOperTemplateName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupOperTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupOperTemplateName.setDescription("A string which is used by a management application to identify the template which is associated with the group. Depends on cipslaAutoGroupOperType, this object refers to cipslaIcmpEchoTmplName in cipslaIcmpEchoTmplTable, or cipslaUdpEchoTmplName in cipslaUdpEchoTmplTable, or cipslaTcpConnTmplName in cipslaTcpConnTmplTable, or cipslaIcmpJitterTmplName in cipslaIcmpJitterTmplTable, or ciscoIpSlaUdpJitterTmplName in ciscoIpSlaUdpJitterTmplTable.")


class _CipslaAutoGroupSchedulerId_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupSchedulerId based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CipslaAutoGroupSchedulerId_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupSchedulerId_Object = MibTableColumn
cipslaAutoGroupSchedulerId = _CipslaAutoGroupSchedulerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 6),
    _CipslaAutoGroupSchedulerId_Type()
)
cipslaAutoGroupSchedulerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedulerId.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedulerId.setDescription("This object refers to the cipslaAutoGroupSchedId in cipslaAutoGroupSchedTable, and is used to schedule this group.")


class _CipslaAutoGroupQoSEnable_Type(TruthValue):
    """Custom type cipslaAutoGroupQoSEnable based on TruthValue"""
    defaultValue = 2


_CipslaAutoGroupQoSEnable_Type.__name__ = "TruthValue"
_CipslaAutoGroupQoSEnable_Object = MibTableColumn
cipslaAutoGroupQoSEnable = _CipslaAutoGroupQoSEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 7),
    _CipslaAutoGroupQoSEnable_Type()
)
cipslaAutoGroupQoSEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupQoSEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupQoSEnable.setDescription("When this object is set to true, QoS is enabled for this group and this group is linked to policy map. The restriction is that after QoS is enabled, it can not be disabled for this group.")
_CipslaAutoGroupOperType_Type = IpSlaOperType
_CipslaAutoGroupOperType_Object = MibTableColumn
cipslaAutoGroupOperType = _CipslaAutoGroupOperType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 8),
    _CipslaAutoGroupOperType_Type()
)
cipslaAutoGroupOperType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupOperType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupOperType.setDescription("This object specifies the type of IP SLA operation. When operation type is not ICMP jitter, then cipslaAutoGroupOperTemplateName must be specified.")


class _CipslaAutoGroupDestIPADEnable_Type(TruthValue):
    """Custom type cipslaAutoGroupDestIPADEnable based on TruthValue"""
    defaultValue = 2


_CipslaAutoGroupDestIPADEnable_Type.__name__ = "TruthValue"
_CipslaAutoGroupDestIPADEnable_Object = MibTableColumn
cipslaAutoGroupDestIPADEnable = _CipslaAutoGroupDestIPADEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 9),
    _CipslaAutoGroupDestIPADEnable_Type()
)
cipslaAutoGroupDestIPADEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIPADEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIPADEnable.setDescription("When this object is set to true, destination IP address is populated through auto-discovery.")


class _CipslaAutoGroupADMeasureRetry_Type(Unsigned32):
    """Custom type cipslaAutoGroupADMeasureRetry based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_CipslaAutoGroupADMeasureRetry_Type.__name__ = "Unsigned32"
_CipslaAutoGroupADMeasureRetry_Object = MibTableColumn
cipslaAutoGroupADMeasureRetry = _CipslaAutoGroupADMeasureRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 10),
    _CipslaAutoGroupADMeasureRetry_Type()
)
cipslaAutoGroupADMeasureRetry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupADMeasureRetry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupADMeasureRetry.setDescription("This object specifies number of measurement retries to be attempted for the discovered end point after the connection to the end point is broken. If there is no re-registration message received, the end point will be in inactive state. When the value of cipslaAutoGroupDestIPADEnable is 'false', the value of this object has no effect.")


class _CipslaAutoGroupADDestIPAgeout_Type(Unsigned32):
    """Custom type cipslaAutoGroupADDestIPAgeout based on Unsigned32"""
    defaultValue = 3600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CipslaAutoGroupADDestIPAgeout_Type.__name__ = "Unsigned32"
_CipslaAutoGroupADDestIPAgeout_Object = MibTableColumn
cipslaAutoGroupADDestIPAgeout = _CipslaAutoGroupADDestIPAgeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 11),
    _CipslaAutoGroupADDestIPAgeout_Type()
)
cipslaAutoGroupADDestIPAgeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupADDestIPAgeout.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupADDestIPAgeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupADDestIPAgeout.setDescription("This object represents the ageout time for the discovered end point. If the end point becomes inactive for the period of ageout time, the end point will be removed from the discovered end point list. When the value of cipslaAutoGroupDestIPADEnable is 'false', the value of this object has no effect.")


class _CipslaAutoGroupStorageType_Type(StorageType):
    """Custom type cipslaAutoGroupStorageType based on StorageType"""
    defaultValue = 3


_CipslaAutoGroupStorageType_Type.__name__ = "StorageType"
_CipslaAutoGroupStorageType_Object = MibTableColumn
cipslaAutoGroupStorageType = _CipslaAutoGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 12),
    _CipslaAutoGroupStorageType_Type()
)
cipslaAutoGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupStorageType.setDescription("The storage type of this conceptual row.")
_CipslaAutoGroupRowStatus_Type = RowStatus
_CipslaAutoGroupRowStatus_Object = MibTableColumn
cipslaAutoGroupRowStatus = _CipslaAutoGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 1, 1, 13),
    _CipslaAutoGroupRowStatus_Type()
)
cipslaAutoGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupRowStatus.setDescription("The status of the conceptual group control row. When the status is active, the other writable objects may be modified unless the scheduler with name specified by cipslaAutoGroupSchedulerId is scheduled.")
_CipslaAutoGroupDestTable_Object = MibTable
cipslaAutoGroupDestTable = _CipslaAutoGroupDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2)
)
if mibBuilder.loadTexts:
    cipslaAutoGroupDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestTable.setDescription("A table contains the list of destination IP addresses and ports associated to the auto measure group destination name.")
_CipslaAutoGroupDestEntry_Object = MibTableRow
cipslaAutoGroupDestEntry = _CipslaAutoGroupDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1)
)
cipslaAutoGroupDestEntry.setIndexNames(
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestName"),
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestIpAddrType"),
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestIpAddr"),
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestPort"),
)
if mibBuilder.loadTexts:
    cipslaAutoGroupDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestEntry.setDescription("An entry containing the destination IP addresses and port configurations associated to auto measure group destination name.")


class _CipslaAutoGroupDestName_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupDestName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipslaAutoGroupDestName_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupDestName_Object = MibTableColumn
cipslaAutoGroupDestName = _CipslaAutoGroupDestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 1),
    _CipslaAutoGroupDestName_Type()
)
cipslaAutoGroupDestName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestName.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestName.setDescription("This is the name for an auto measure group destination.")
_CipslaAutoGroupDestIpAddrType_Type = InetAddressType
_CipslaAutoGroupDestIpAddrType_Object = MibTableColumn
cipslaAutoGroupDestIpAddrType = _CipslaAutoGroupDestIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 2),
    _CipslaAutoGroupDestIpAddrType_Type()
)
cipslaAutoGroupDestIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIpAddrType.setDescription("The type of the internet address of a destination for an auto measure group.")
_CipslaAutoGroupDestIpAddr_Type = InetAddress
_CipslaAutoGroupDestIpAddr_Object = MibTableColumn
cipslaAutoGroupDestIpAddr = _CipslaAutoGroupDestIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 3),
    _CipslaAutoGroupDestIpAddr_Type()
)
cipslaAutoGroupDestIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestIpAddr.setDescription("The internet address of a destination for an auto measure group. The type of this address is determined by the value of cipslaAutoGroupDestIpAddrType.")
_CipslaAutoGroupDestPort_Type = InetPortNumber
_CipslaAutoGroupDestPort_Object = MibTableColumn
cipslaAutoGroupDestPort = _CipslaAutoGroupDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 4),
    _CipslaAutoGroupDestPort_Type()
)
cipslaAutoGroupDestPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestPort.setDescription("This object represents the destination port number. For ICMP echo and ICMP jitter, the suggested value is '0'.")


class _CipslaAutoGroupDestStorageType_Type(StorageType):
    """Custom type cipslaAutoGroupDestStorageType based on StorageType"""
    defaultValue = 3


_CipslaAutoGroupDestStorageType_Type.__name__ = "StorageType"
_CipslaAutoGroupDestStorageType_Object = MibTableColumn
cipslaAutoGroupDestStorageType = _CipslaAutoGroupDestStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 5),
    _CipslaAutoGroupDestStorageType_Type()
)
cipslaAutoGroupDestStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestStorageType.setDescription("The storage type of this conceptual row. By default the entry will be saved into non-volatile memory.")
_CipslaAutoGroupDestRowStatus_Type = RowStatus
_CipslaAutoGroupDestRowStatus_Object = MibTableColumn
cipslaAutoGroupDestRowStatus = _CipslaAutoGroupDestRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 2, 1, 6),
    _CipslaAutoGroupDestRowStatus_Type()
)
cipslaAutoGroupDestRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupDestRowStatus.setDescription("The status of the conceptual destination table control row. No other objects in this row need to be set before this object can become active. During 'destroy', when cipslaAutoGroupDestIpAddr is specified as '0.0.0.0' and cipslaAutoGroupDestPort is specified as '0', then all the rows with same cipslaAutoGroupDestName will be deleted.")
_CipslaReactTable_Object = MibTable
cipslaReactTable = _CipslaReactTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3)
)
if mibBuilder.loadTexts:
    cipslaReactTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactTable.setDescription("A table that contains reaction configurations for templates. Each conceptual row in cipslaReactTable corresponds to a reaction configured for one template. Each template can have multiple reactions and hence there can be multiple rows for a particular template. Different template types can have different reactions. The reaction type is specified as cipslaReactVar based upon template type as some reaction types are applicable just for specific template types.")
_CipslaReactEntry_Object = MibTableRow
cipslaReactEntry = _CipslaReactEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1)
)
cipslaReactEntry.setIndexNames(
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupOperType"),
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactConfigIndex"),
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupOperTemplateName"),
)
if mibBuilder.loadTexts:
    cipslaReactEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactEntry.setDescription("A base list of objects that define a conceptual reaction configuration control row.")


class _CipslaReactConfigIndex_Type(Unsigned32):
    """Custom type cipslaReactConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipslaReactConfigIndex_Type.__name__ = "Unsigned32"
_CipslaReactConfigIndex_Object = MibTableColumn
cipslaReactConfigIndex = _CipslaReactConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 1),
    _CipslaReactConfigIndex_Type()
)
cipslaReactConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaReactConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactConfigIndex.setDescription("This object along with cipslaAutoGroupOperType and cipslaAutoGroupOperTemplateName identifies a particular reaction-configuration for one IP SLA template. This number is persistent across reboots.")
_CipslaReactVar_Type = IpSlaReactVar
_CipslaReactVar_Object = MibTableColumn
cipslaReactVar = _CipslaReactVar_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 2),
    _CipslaReactVar_Type()
)
cipslaReactVar.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactVar.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactVar.setDescription("This object specifies the type of reaction configured for an IP SLA template. Default value is 'rtt' for ICMP echo, UDP echo and TCP connect. Default value is 'jitterAvg' for UDP jitter and ICMP jitter. The reaction types 'rtt', 'timeout', 'connectionLoss' and 'verifyError' can be configured for all template types. The reaction types 'jitterSDAvg', 'jitterDSAvg', 'jitterAvg', 'packetLateArrival', 'packetOutOfSequence', 'maxOfPositiveSD', 'maxOfNegativeSD', 'maxOfPositiveDS' 'maxOfNegativeDS', 'mos' and 'icpif' can be configured for UDP jitter and ICMP jitter types only. The reaction types 'packetLossDS', 'packetLossSD' and 'packetMIA' can be configured for UDP jitter type only. The reaction types 'successivePacketLoss', 'maxOfLatencyDS', 'maxOfLatencySD', 'latencyDSAvg', 'latencySDAvg' and 'packetLoss' can be configured for ICMP jitter type only.")


class _CipslaReactThresholdType_Type(Integer32):
    """Custom type cipslaReactThresholdType based on Integer32"""
    defaultValue = 1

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
        *(("never", 1),
          ("immediate", 2),
          ("consecutive", 3),
          ("xOfy", 4),
          ("average", 5))
    )


_CipslaReactThresholdType_Type.__name__ = "Integer32"
_CipslaReactThresholdType_Object = MibTableColumn
cipslaReactThresholdType = _CipslaReactThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 3),
    _CipslaReactThresholdType_Type()
)
cipslaReactThresholdType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactThresholdType.setDescription("This object specifies the conditions under which a notification ( trap ) is sent. The rttMonReactOccurred object defined in rttMonReactTable in CISCO-RTTMON-MIB will change accordingly: never(1) - rttMonReactOccurred is never set immediate(2) - rttMonReactOccurred is set to 'true' when the value of parameter for which reaction is configured ( e.g rtt, jitterAvg, packetLossSD, mos etc ) violates the threshold. Conversely, rttMonReactOccurred is set to 'false' when the parameter ( e.g rtt, jitterAvg, packetLossSD, mos etc ) is below the threshold limits. consecutive(3) - rttMonReactOccurred is set to true when the value of parameter for which reaction is configured ( e.g rtt, jitterAvg, packetLossSD, mos etc ) violates the threshold for configured consecutive times. Conversely, rttMonReactOccurred is set to false when the value of parameter ( e.g rtt, jitterAvg packetLossSD, mos etc ) is below the threshold limits for the same number of consecutive operations. xOfy(4) - rttMonReactOccurred is set to true when x ( as specified by cipslaReactThresholdCountX ) out of the last y ( as specified by cipslaReacthresholdCountY ) times the value of parameter for which the reaction is configured ( e.g rtt, jitterAvg, packetLossSD, mos etc ) violates the threshold. Conversely, it is set to false when x, out of the last y times the value of parameter ( e.g rtt, jitterAvg, packetLossSD, mos ) is below the threshold limits. NOTE: If x > y, this will never generate a reaction. average(5) - rttMonReactOccurred is set to true when the average ( cipslaReactThresholdCountX times ) value of parameter for which reaction is configured ( e.g rtt, jitterAvg, packetLossSD, mos etc ) violates the threshold condition. Conversely, it is set to false when the average value of parameter ( e.g rtt, jitterAvg, packetLossSD, mos etc ) is below the threshold limits. If this value is changed by a management station, rttMonReactOccurred is set to false, but no reaction is generated if the prior value of rttMonReactOccurred was true.")


class _CipslaReactActionType_Type(Integer32):
    """Custom type cipslaReactActionType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("notificationOnly", 2))
    )


_CipslaReactActionType_Type.__name__ = "Integer32"
_CipslaReactActionType_Object = MibTableColumn
cipslaReactActionType = _CipslaReactActionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 4),
    _CipslaReactActionType_Type()
)
cipslaReactActionType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactActionType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactActionType.setDescription("Specifies what type, if any, of reaction to generate if one of the watched (reaction-configuration ) conditions is satisfied: none(1) - no reaction is generated notificationOnly(2) - a notification is generated")
_CipslaReactThresholdRising_Type = Unsigned32
_CipslaReactThresholdRising_Object = MibTableColumn
cipslaReactThresholdRising = _CipslaReactThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 5),
    _CipslaReactThresholdRising_Type()
)
cipslaReactThresholdRising.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactThresholdRising.setDescription("This object defines the higher threshold limit. If the value ( e.g rtt, jitterAvg, packetLossSD etc ) rises above this limit and if the condition specified in cipslaReactThresholdType is satisfied, a notification is generated. Default value of cipslaReactThresholdRising for 'rtt' is 5000 'jitterAvg' is 100. 'jitterSDAvg' is 100. 'jitterDSAvg' 100. 'packetLossSD' is 10000. 'packetLossDS' is 10000. 'mos' is 500. 'icpif' is 93. 'packetMIA' is 10000. 'packetLateArrival' is 10000. 'packetOutOfSequence' is 10000. 'maxOfPositiveSD' is 10000. 'maxOfNegativeSD' is 10000. 'maxOfPositiveDS' is 10000. 'maxOfNegativeDS' is 10000. 'successivePacketLoss' is 1000. 'maxOfLatencyDS' is 5000. 'maxOfLatencySD' is 5000. 'latencyDSAvg' is 5000. 'latencySDAvg' is 5000. 'packetLoss' is 10000. This object is not applicable if the cipslaReactVar is 'timeout', 'connectionLoss' or 'verifyError'. For 'timeout', 'connectionLoss' and 'verifyError' default value of cipslaReactThresholdRising will be 0.")
_CipslaReactThresholdFalling_Type = Unsigned32
_CipslaReactThresholdFalling_Object = MibTableColumn
cipslaReactThresholdFalling = _CipslaReactThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 6),
    _CipslaReactThresholdFalling_Type()
)
cipslaReactThresholdFalling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactThresholdFalling.setDescription("This object defines a lower threshold limit. If the value ( e.g rtt, jitterAvg, packetLossSD etc ) falls below this limit and if the condition specified in cipslaReactThresholdType is satisfied, a notification is generated. This object value can not bigger than cipslaReactThresholdRising value. Default value of cipslaReactThresholdFalling 'rtt' is 3000 'jitterAvg' is 100. 'jitterSDAvg' is 100. 'jitterDSAvg' 100. 'packetLossSD' is 10000. 'packetLossDS' is 10000. 'mos' is 500. 'icpif' is 93. 'packetMIA' is 10000. 'packetLateArrival' is 10000. 'packetOutOfSequence' is 10000. 'maxOfPositiveSD' is 10000. 'maxOfNegativeSD' is 10000. 'maxOfPositiveDS' is 10000. 'maxOfNegativeDS' is 10000. 'successivePacketLoss' is 1000. 'maxOfLatencyDS' is 3000. 'maxOfLatencySD' is 3000. 'latencyDSAvg' is 3000. 'latencySDAvg' is 3000. 'packetLoss' is 10000. This object is not applicable if the cipslaReactVar is 'timeout', 'connectionLoss' or 'verifyError'. For 'timeout', 'connectionLoss' and 'verifyError', default value of cipslaReactThresholdFalling will be 0.")


class _CipslaReactThresholdCountX_Type(Unsigned32):
    """Custom type cipslaReactThresholdCountX based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CipslaReactThresholdCountX_Type.__name__ = "Unsigned32"
_CipslaReactThresholdCountX_Object = MibTableColumn
cipslaReactThresholdCountX = _CipslaReactThresholdCountX_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 7),
    _CipslaReactThresholdCountX_Type()
)
cipslaReactThresholdCountX.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactThresholdCountX.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactThresholdCountX.setDescription("If cipslaReactThresholdType value is 'xOfy', this object defines the 'x' value. If cipslaReactThresholdType value is 'consecutive' this object defines the number of consecutive occurrences that needs threshold violation before setting cipslaReactOccurred as true. If cipslaReactThresholdType value is 'average' this object defines the number of samples that needs be considered for calculating average. This object has no meaning if cipslaReactThresholdType has value of 'never' and 'immediate'.")


class _CipslaReactThresholdCountY_Type(Unsigned32):
    """Custom type cipslaReactThresholdCountY based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CipslaReactThresholdCountY_Type.__name__ = "Unsigned32"
_CipslaReactThresholdCountY_Object = MibTableColumn
cipslaReactThresholdCountY = _CipslaReactThresholdCountY_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 8),
    _CipslaReactThresholdCountY_Type()
)
cipslaReactThresholdCountY.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactThresholdCountY.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactThresholdCountY.setDescription("This object defines the 'y' value of the xOfy condition if cipslaReactThresholdType is 'xOfy'. The default for the 'y' value is 5. For other values of cipslaReactThresholdType, this object is not applicable.")


class _CipslaReactStorageType_Type(StorageType):
    """Custom type cipslaReactStorageType based on StorageType"""
    defaultValue = 3


_CipslaReactStorageType_Type.__name__ = "StorageType"
_CipslaReactStorageType_Object = MibTableColumn
cipslaReactStorageType = _CipslaReactStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 9),
    _CipslaReactStorageType_Type()
)
cipslaReactStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactStorageType.setDescription("The storage type of this conceptual row. By default the entry will be saved into non-volatile memory.")
_CipslaReactRowStatus_Type = RowStatus
_CipslaReactRowStatus_Object = MibTableColumn
cipslaReactRowStatus = _CipslaReactRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 3, 1, 10),
    _CipslaReactRowStatus_Type()
)
cipslaReactRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaReactRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaReactRowStatus.setDescription("This objects indicates the status of the conceptual Reaction Control Row. When this object moves to active state, the conceptual row is monitored and notifications are generated when threshold violation takes place. In order for this object to become active cipslaReactVar must be defined. All other objects assume default values. When the status is active, the following objects in that row can be modified. cipslaReactThresholdType, cipslaReactActionType, cipslaReactThresholdRising, cipslaReactThresholdFalling, cipslaReactThresholdCountX, cipslaReactThresholdCountY, cipslaReactStorageType This object can be set to 'destroy' from any value at any time. When this object is set to 'destroy' no reaction configuration would exist. The reaction configuration for the template is removed.")
_CipslaAutoGroupSchedTable_Object = MibTable
cipslaAutoGroupSchedTable = _CipslaAutoGroupSchedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4)
)
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedTable.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedTable.setDescription("A table of group scheduling definitions.")
_CipslaAutoGroupSchedEntry_Object = MibTableRow
cipslaAutoGroupSchedEntry = _CipslaAutoGroupSchedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1)
)
cipslaAutoGroupSchedEntry.setIndexNames(
    (0, "CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedId"),
)
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedEntry.setDescription("A list of objects that define specific configuration for group scheduling.")


class _CipslaAutoGroupSchedId_Type(SnmpAdminString):
    """Custom type cipslaAutoGroupSchedId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CipslaAutoGroupSchedId_Type.__name__ = "SnmpAdminString"
_CipslaAutoGroupSchedId_Object = MibTableColumn
cipslaAutoGroupSchedId = _CipslaAutoGroupSchedId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 1),
    _CipslaAutoGroupSchedId_Type()
)
cipslaAutoGroupSchedId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedId.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedId.setDescription("This string uniquely identifies a row in the cipslaAutoGroupSchedTable.")


class _CipslaAutoGroupSchedPeriod_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedPeriod based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 99000),
    )


_CipslaAutoGroupSchedPeriod_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedPeriod_Object = MibTableColumn
cipslaAutoGroupSchedPeriod = _CipslaAutoGroupSchedPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 2),
    _CipslaAutoGroupSchedPeriod_Type()
)
cipslaAutoGroupSchedPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedPeriod.setDescription("Specifies the time duration between initiating two IP SLA operations generated via the auto measure group.")


class _CipslaAutoGroupSchedInterval_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedInterval based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 604800),
    )


_CipslaAutoGroupSchedInterval_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedInterval_Object = MibTableColumn
cipslaAutoGroupSchedInterval = _CipslaAutoGroupSchedInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 3),
    _CipslaAutoGroupSchedInterval_Type()
)
cipslaAutoGroupSchedInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedInterval.setDescription("Specifies the duration between initiating each RTT operation for one IP SLA operation generated via the auto measure group. The value of this object is only effective when both cipslaAutoGroupSchedMaxInterval and cipslaAutoGroupSchedMinInterval have zero values.")


class _CipslaAutoGroupSchedLife_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedLife based on Unsigned32"""
    defaultValue = 3600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CipslaAutoGroupSchedLife_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedLife_Object = MibTableColumn
cipslaAutoGroupSchedLife = _CipslaAutoGroupSchedLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 4),
    _CipslaAutoGroupSchedLife_Type()
)
cipslaAutoGroupSchedLife.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedLife.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedLife.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedLife.setDescription("This object specifies the life of all the operations that are getting group scheduled. This value will be placed into cipslaAutoGroupSchedRttLife object when this conceptual control row becomes 'active'. The value 2147483647 has a special meaning. When this object is set to 2147483647, the rttMonCtrlOperRttLife object for all the operations will not decrement, and thus the life time of the operation will never end.")


class _CipslaAutoGroupSchedAgeout_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedAgeout based on Unsigned32"""
    defaultValue = 3600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2073600),
    )


_CipslaAutoGroupSchedAgeout_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedAgeout_Object = MibTableColumn
cipslaAutoGroupSchedAgeout = _CipslaAutoGroupSchedAgeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 5),
    _CipslaAutoGroupSchedAgeout_Type()
)
cipslaAutoGroupSchedAgeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedAgeout.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedAgeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedAgeout.setDescription("This object specifies the ageout value of the operations that are getting group scheduled. This value will be placed into rttMonSchedAdminConceptRowAgeout object for each of the operations in the group when this conceptual control row becomes 'active'. When this value is set to zero, the operations will never ageout.")


class _CipslaAutoGroupSchedMaxInterval_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedMaxInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 604800),
    )


_CipslaAutoGroupSchedMaxInterval_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedMaxInterval_Object = MibTableColumn
cipslaAutoGroupSchedMaxInterval = _CipslaAutoGroupSchedMaxInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 6),
    _CipslaAutoGroupSchedMaxInterval_Type()
)
cipslaAutoGroupSchedMaxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMaxInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMaxInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMaxInterval.setDescription("Specifies the max duration between initiating each RTT operation for one IP SLA operation in the group.")


class _CipslaAutoGroupSchedMinInterval_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedMinInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 604800),
    )


_CipslaAutoGroupSchedMinInterval_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedMinInterval_Object = MibTableColumn
cipslaAutoGroupSchedMinInterval = _CipslaAutoGroupSchedMinInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 7),
    _CipslaAutoGroupSchedMinInterval_Type()
)
cipslaAutoGroupSchedMinInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMinInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMinInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedMinInterval.setDescription("Specifies the min duration between initiating each RTT operation for one IP SLA operation in the group. The value of this object should be lower than the value of cipslaAutoGroupSchedMaxInterval.")


class _CipslaAutoGroupSchedStartTime_Type(Unsigned32):
    """Custom type cipslaAutoGroupSchedStartTime based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 604800),
    )


_CipslaAutoGroupSchedStartTime_Type.__name__ = "Unsigned32"
_CipslaAutoGroupSchedStartTime_Object = MibTableColumn
cipslaAutoGroupSchedStartTime = _CipslaAutoGroupSchedStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 8),
    _CipslaAutoGroupSchedStartTime_Type()
)
cipslaAutoGroupSchedStartTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedStartTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedStartTime.setDescription("This is the time in seconds after which the operations of the associated groups will take transition to active state. When set to the value other than '1' (pending), then all objects in this row cannot be modified.")


class _CipslaAutoGroupSchedStorageType_Type(StorageType):
    """Custom type cipslaAutoGroupSchedStorageType based on StorageType"""
    defaultValue = 3


_CipslaAutoGroupSchedStorageType_Type.__name__ = "StorageType"
_CipslaAutoGroupSchedStorageType_Object = MibTableColumn
cipslaAutoGroupSchedStorageType = _CipslaAutoGroupSchedStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 9),
    _CipslaAutoGroupSchedStorageType_Type()
)
cipslaAutoGroupSchedStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedStorageType.setDescription("The storage type of this conceptual row. By default the entry will be saved into non-volatile memory.")
_CipslaAutoGroupSchedRowStatus_Type = RowStatus
_CipslaAutoGroupSchedRowStatus_Object = MibTableColumn
cipslaAutoGroupSchedRowStatus = _CipslaAutoGroupSchedRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 1, 4, 1, 10),
    _CipslaAutoGroupSchedRowStatus_Type()
)
cipslaAutoGroupSchedRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipslaAutoGroupSchedRowStatus.setDescription("The status of the conceptual group schedule control row. When the status is active and the value of cipslaAutoGroupSchedStartTime is '1', the other writable objects may be modified. This object can be set to 'destroy' from any value at any time. When this object is set to 'destroy' it will stop all the operations which had been group scheduled by it earlier, before destroying the group schedule control row.")
_CiscoIpSlaAutoMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpSlaAutoMIBConform = _CiscoIpSlaAutoMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2)
)
_CiscoIpSlaAutoMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpSlaAutoMIBCompliances = _CiscoIpSlaAutoMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 1)
)
_CiscoIpSlaAutoMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpSlaAutoMIBGroups = _CiscoIpSlaAutoMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 2)
)

# Managed Objects groups

ciscoIpSlaAutoGroupConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 2, 1)
)
ciscoIpSlaAutoGroupConfGroup.setObjects(
      *(("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDescription"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestinationName"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupADDestPort"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupOperTemplateName"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedulerId"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupQoSEnable"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupOperType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestIPADEnable"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupADMeasureRetry"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupADDestIPAgeout"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupStorageType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupConfGroup.setDescription("A collection of objects related to IP SLA auto meaure group configuration.")

ciscoIpSlaAutoGroupDestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 2, 2)
)
ciscoIpSlaAutoGroupDestGroup.setObjects(
      *(("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestStorageType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupDestRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupDestGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupDestGroup.setDescription("A collection of objects related to IP SLA auto measure group destination configuration.")

ciscoIpSlaAutoGroupReactGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 2, 3)
)
ciscoIpSlaAutoGroupReactGroup.setObjects(
      *(("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactVar"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactThresholdType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactActionType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactThresholdRising"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactThresholdFalling"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactThresholdCountX"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactThresholdCountY"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactStorageType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaReactRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupReactGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupReactGroup.setDescription("A collection of objects related to IP SLA auto measure reaction configuration.")

ciscoIpSlaAutoGroupSchedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 2, 4)
)
ciscoIpSlaAutoGroupSchedGroup.setObjects(
      *(("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedPeriod"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedInterval"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedLife"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedAgeout"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedMaxInterval"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedMinInterval"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedStartTime"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedStorageType"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "cipslaAutoGroupSchedRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupSchedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpSlaAutoGroupSchedGroup.setDescription("A collection of objects related to IP SLA auto measure group schedule configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpSlaAutoMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 633, 2, 1, 1)
)
ciscoIpSlaAutoMIBCompliance.setObjects(
      *(("CISCO-IPSLA-AUTOMEASURE-MIB", "ciscoIpSlaAutoGroupConfGroup"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "ciscoIpSlaAutoGroupDestGroup"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "ciscoIpSlaAutoGroupReactGroup"),
        ("CISCO-IPSLA-AUTOMEASURE-MIB", "ciscoIpSlaAutoGroupSchedGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpSlaAutoMIBCompliance.setDescription("The compliance statement for IP SLA (1) Auto Measure Group Table (2) Destination Table (3) Reaction Table (4) Group Schedule Table")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSLA-AUTOMEASURE-MIB",
    **{"ciscoIpSlaAutoMIB": ciscoIpSlaAutoMIB,
       "ciscoIpSlaAutoMIBNotifs": ciscoIpSlaAutoMIBNotifs,
       "ciscoIpSlaAutoMIBObjects": ciscoIpSlaAutoMIBObjects,
       "cipslaAutoGroupTable": cipslaAutoGroupTable,
       "cipslaAutoGroupEntry": cipslaAutoGroupEntry,
       "cipslaAutoGroupName": cipslaAutoGroupName,
       "cipslaAutoGroupDescription": cipslaAutoGroupDescription,
       "cipslaAutoGroupDestinationName": cipslaAutoGroupDestinationName,
       "cipslaAutoGroupADDestPort": cipslaAutoGroupADDestPort,
       "cipslaAutoGroupOperTemplateName": cipslaAutoGroupOperTemplateName,
       "cipslaAutoGroupSchedulerId": cipslaAutoGroupSchedulerId,
       "cipslaAutoGroupQoSEnable": cipslaAutoGroupQoSEnable,
       "cipslaAutoGroupOperType": cipslaAutoGroupOperType,
       "cipslaAutoGroupDestIPADEnable": cipslaAutoGroupDestIPADEnable,
       "cipslaAutoGroupADMeasureRetry": cipslaAutoGroupADMeasureRetry,
       "cipslaAutoGroupADDestIPAgeout": cipslaAutoGroupADDestIPAgeout,
       "cipslaAutoGroupStorageType": cipslaAutoGroupStorageType,
       "cipslaAutoGroupRowStatus": cipslaAutoGroupRowStatus,
       "cipslaAutoGroupDestTable": cipslaAutoGroupDestTable,
       "cipslaAutoGroupDestEntry": cipslaAutoGroupDestEntry,
       "cipslaAutoGroupDestName": cipslaAutoGroupDestName,
       "cipslaAutoGroupDestIpAddrType": cipslaAutoGroupDestIpAddrType,
       "cipslaAutoGroupDestIpAddr": cipslaAutoGroupDestIpAddr,
       "cipslaAutoGroupDestPort": cipslaAutoGroupDestPort,
       "cipslaAutoGroupDestStorageType": cipslaAutoGroupDestStorageType,
       "cipslaAutoGroupDestRowStatus": cipslaAutoGroupDestRowStatus,
       "cipslaReactTable": cipslaReactTable,
       "cipslaReactEntry": cipslaReactEntry,
       "cipslaReactConfigIndex": cipslaReactConfigIndex,
       "cipslaReactVar": cipslaReactVar,
       "cipslaReactThresholdType": cipslaReactThresholdType,
       "cipslaReactActionType": cipslaReactActionType,
       "cipslaReactThresholdRising": cipslaReactThresholdRising,
       "cipslaReactThresholdFalling": cipslaReactThresholdFalling,
       "cipslaReactThresholdCountX": cipslaReactThresholdCountX,
       "cipslaReactThresholdCountY": cipslaReactThresholdCountY,
       "cipslaReactStorageType": cipslaReactStorageType,
       "cipslaReactRowStatus": cipslaReactRowStatus,
       "cipslaAutoGroupSchedTable": cipslaAutoGroupSchedTable,
       "cipslaAutoGroupSchedEntry": cipslaAutoGroupSchedEntry,
       "cipslaAutoGroupSchedId": cipslaAutoGroupSchedId,
       "cipslaAutoGroupSchedPeriod": cipslaAutoGroupSchedPeriod,
       "cipslaAutoGroupSchedInterval": cipslaAutoGroupSchedInterval,
       "cipslaAutoGroupSchedLife": cipslaAutoGroupSchedLife,
       "cipslaAutoGroupSchedAgeout": cipslaAutoGroupSchedAgeout,
       "cipslaAutoGroupSchedMaxInterval": cipslaAutoGroupSchedMaxInterval,
       "cipslaAutoGroupSchedMinInterval": cipslaAutoGroupSchedMinInterval,
       "cipslaAutoGroupSchedStartTime": cipslaAutoGroupSchedStartTime,
       "cipslaAutoGroupSchedStorageType": cipslaAutoGroupSchedStorageType,
       "cipslaAutoGroupSchedRowStatus": cipslaAutoGroupSchedRowStatus,
       "ciscoIpSlaAutoMIBConform": ciscoIpSlaAutoMIBConform,
       "ciscoIpSlaAutoMIBCompliances": ciscoIpSlaAutoMIBCompliances,
       "ciscoIpSlaAutoMIBCompliance": ciscoIpSlaAutoMIBCompliance,
       "ciscoIpSlaAutoMIBGroups": ciscoIpSlaAutoMIBGroups,
       "ciscoIpSlaAutoGroupConfGroup": ciscoIpSlaAutoGroupConfGroup,
       "ciscoIpSlaAutoGroupDestGroup": ciscoIpSlaAutoGroupDestGroup,
       "ciscoIpSlaAutoGroupReactGroup": ciscoIpSlaAutoGroupReactGroup,
       "ciscoIpSlaAutoGroupSchedGroup": ciscoIpSlaAutoGroupSchedGroup}
)
