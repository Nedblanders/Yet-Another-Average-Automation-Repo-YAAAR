# SNMP MIB module (CISCO-CLUSTER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CLUSTER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:19 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TAddress,
 TDomain,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TAddress",
    "TDomain",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoClusterMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134)
)
if mibBuilder.loadTexts:
    ciscoClusterMIB.setRevisions(
        ("2005-11-18 00:00",
         "1999-07-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoClusterMIB.setLastUpdated("200511180000Z")
if mibBuilder.loadTexts:
    ciscoClusterMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoClusterMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-sibu@cisco.com")
if mibBuilder.loadTexts:
    ciscoClusterMIB.setDescription("The MIB module for the management of a group of devices called a 'cluster'. A cluster comprises: 1. A command switch, which is a device that can provide a single point of management (including SNMP, Web Console and CLI/Telnet Console) for the devices in the cluster; 2. Zero or more expansion switches, or called the cluster members throughout the context of this MIB, which are devices that can be managed via a command switch. The command switch is also considered as a cluster member. Thus it has an entry in the MIB tables defined below for cluster members. Only the command switch IP address, passwords, and SNMP community strings need to be configured in order to provide management access to members of the cluster. The Entity MIB is cross-referenced from this MIB for some of its table entries, which contain useful information about a cluster. For example, in the Entity MIB, there is the logical table which contains the community string. This information is used to access detailed management information for some logical entity (the cluster, in this case). To determine if a particular device can be a command switch or a member switch please refer to the device's user's guide.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoClusterMIBObjects_ObjectIdentity = ObjectIdentity
ciscoClusterMIBObjects = _CiscoClusterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1)
)
_CcStatus_ObjectIdentity = ObjectIdentity
ccStatus = _CcStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1)
)


class _CcStatusClusterName_Type(SnmpAdminString):
    """Custom type ccStatusClusterName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_CcStatusClusterName_Type.__name__ = "SnmpAdminString"
_CcStatusClusterName_Object = MibScalar
ccStatusClusterName = _CcStatusClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 1),
    _CcStatusClusterName_Type()
)
ccStatusClusterName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccStatusClusterName.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusClusterName.setDescription("The name of the cluster. Cluster command switch functionality is only enabled if this object is a non-NULL string. Strings containing all blanks or a NULL string will disable the cluster. This object and ccStatusClusterMode in this MIB are the only objects that will be instantiated if the command switch functionality is not enabled.")


class _CcStatusClusterMode_Type(Integer32):
    """Custom type ccStatusClusterMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("commandDevice", 1),
          ("memberDevice", 2),
          ("none", 3))
    )


_CcStatusClusterMode_Type.__name__ = "Integer32"
_CcStatusClusterMode_Object = MibScalar
ccStatusClusterMode = _CcStatusClusterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 2),
    _CcStatusClusterMode_Type()
)
ccStatusClusterMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusClusterMode.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusClusterMode.setDescription("The mode of the device. A device can become a member switch only when it is added to the cluster at the command switch. For devices that do not belong to any cluster, the ccStatusClusterMode is set to 'none'.")
_CcStatusCommanderTDomain_Type = TDomain
_CcStatusCommanderTDomain_Object = MibScalar
ccStatusCommanderTDomain = _CcStatusCommanderTDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 3),
    _CcStatusCommanderTDomain_Type()
)
ccStatusCommanderTDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusCommanderTDomain.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusCommanderTDomain.setDescription("Indicates the kind of transport service used by the command switch of the cluster. Possible values for this object, such as snmpUDPDomain, are defined in the Transport Mappings for SNMPv2 document (RFC 1906).")
_CcStatusCommanderTAddress_Type = TAddress
_CcStatusCommanderTAddress_Object = MibScalar
ccStatusCommanderTAddress = _CcStatusCommanderTAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 4),
    _CcStatusCommanderTAddress_Type()
)
ccStatusCommanderTAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusCommanderTAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusCommanderTAddress.setDescription("The transport service address of the command switch of the cluster. The address is formatted according to the corresponding value of ccStatusCommanderTDomain. For snmpUDPDomain, a TAddress is 6 octets long, the initial 4 octets containing the IP-address in network-byte order and the last 2 containing the UDP port in network-byte order. Consult 'Transport Mappings for Version 2 of the Simple Network Management Protocol' (RFC 1906) for further information on snmpUDPDomain.")
_CcStatusCommanderMacAddress_Type = MacAddress
_CcStatusCommanderMacAddress_Object = MibScalar
ccStatusCommanderMacAddress = _CcStatusCommanderMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 5),
    _CcStatusCommanderMacAddress_Type()
)
ccStatusCommanderMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusCommanderMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusCommanderMacAddress.setDescription("The management MAC address of the command switch of the cluster.")


class _CcStatusTimeOfLastChange_Type(TimeStamp):
    """Custom type ccStatusTimeOfLastChange based on TimeStamp"""
    defaultValue = 0


_CcStatusTimeOfLastChange_Type.__name__ = "TimeStamp"
_CcStatusTimeOfLastChange_Object = MibScalar
ccStatusTimeOfLastChange = _CcStatusTimeOfLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 6),
    _CcStatusTimeOfLastChange_Type()
)
ccStatusTimeOfLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusTimeOfLastChange.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusTimeOfLastChange.setDescription("The value of sysUpTime on the command switch when the last time the value of an instance of ccMemberOperStatus changed. The value 0 indicates that no member's status has ever changed since commander system initialization.")
_CcStatusLastNMSAddMemberTDomain_Type = TDomain
_CcStatusLastNMSAddMemberTDomain_Object = MibScalar
ccStatusLastNMSAddMemberTDomain = _CcStatusLastNMSAddMemberTDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 7),
    _CcStatusLastNMSAddMemberTDomain_Type()
)
ccStatusLastNMSAddMemberTDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusLastNMSAddMemberTDomain.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusLastNMSAddMemberTDomain.setDescription("Indicates the kind of transport service used by the the last NMS tried to add a member to the cluster.")
_CcStatusLastNMSAddMemberTAddress_Type = TAddress
_CcStatusLastNMSAddMemberTAddress_Object = MibScalar
ccStatusLastNMSAddMemberTAddress = _CcStatusLastNMSAddMemberTAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 8),
    _CcStatusLastNMSAddMemberTAddress_Type()
)
ccStatusLastNMSAddMemberTAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusLastNMSAddMemberTAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusLastNMSAddMemberTAddress.setDescription("The transport service address of the last NMS which tried to add a member to the cluster. The address is formatted according to the corresponding value of ccStatusLastNMSAddMemberTDomain.")


class _CcStatusLastFailureAddMember_Type(Integer32):
    """Custom type ccStatusLastFailureAddMember based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("password", 2),
          ("overmax", 3),
          ("noncandidate", 4),
          ("memberNumberInUse", 5),
          ("unreachable", 6))
    )


_CcStatusLastFailureAddMember_Type.__name__ = "Integer32"
_CcStatusLastFailureAddMember_Object = MibScalar
ccStatusLastFailureAddMember = _CcStatusLastFailureAddMember_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 9),
    _CcStatusLastFailureAddMember_Type()
)
ccStatusLastFailureAddMember.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusLastFailureAddMember.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusLastFailureAddMember.setDescription("The reason why the last NMS was unable to add a switch to be a member of the cluster. password: The member has an enable password configured. overmax: Adding the member exceeds the maximum number of cluster members supported by the command switch. See ccStatusMaxNumberOfMembers. noncandidate: The member is not a candidate switch, or it does not show up in the candidate table. memberNumberInUse: The member number is used by an existing member in the cluster. unreachable: The member is a candidate but is unreachable or has no connectivity.")
_CcStatusMaxNumberOfMembers_Type = Unsigned32
_CcStatusMaxNumberOfMembers_Object = MibScalar
ccStatusMaxNumberOfMembers = _CcStatusMaxNumberOfMembers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 10),
    _CcStatusMaxNumberOfMembers_Type()
)
ccStatusMaxNumberOfMembers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccStatusMaxNumberOfMembers.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusMaxNumberOfMembers.setDescription("The maximum number of cluster members allowed in the cluster. The command switch is considered as a cluster member also.")


class _CcStatusMemberOrder_Type(SnmpAdminString):
    """Custom type ccStatusMemberOrder based on SnmpAdminString"""
    defaultValue = OctetString("")


_CcStatusMemberOrder_Type.__name__ = "SnmpAdminString"
_CcStatusMemberOrder_Object = MibScalar
ccStatusMemberOrder = _CcStatusMemberOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 1, 11),
    _CcStatusMemberOrder_Type()
)
ccStatusMemberOrder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccStatusMemberOrder.setStatus("current")
if mibBuilder.loadTexts:
    ccStatusMemberOrder.setDescription("The suggested order in which the cluster members are displayed in network management applications. The format of the string is n1,n2,n3,n4, ..., where is any valid member number in the cluster. The member numbers are separated by commas with no spaces in between. An example of the object's value is '3,8,14,0,2' for a cluster containing member numbers 0, 2, 3, 8, and 14.")
_CcMember_ObjectIdentity = ObjectIdentity
ccMember = _CcMember_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2)
)
_CcMemberTable_Object = MibTable
ccMemberTable = _CcMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberTable.setDescription("This table contains one row per cluster member, including the command switch.")
_CcMemberEntry_Object = MibTableRow
ccMemberEntry = _CcMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1)
)
ccMemberEntry.setIndexNames(
    (0, "CISCO-CLUSTER-MIB", "ccMemberMacAddress"),
)
if mibBuilder.loadTexts:
    ccMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberEntry.setDescription("An entry containing cluster management information applicable to a particular cluster member.")
_CcMemberMacAddress_Type = MacAddress
_CcMemberMacAddress_Object = MibTableColumn
ccMemberMacAddress = _CcMemberMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1, 1),
    _CcMemberMacAddress_Type()
)
ccMemberMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccMemberMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberMacAddress.setDescription("The management MAC address of the member device.")
_CcMemberNumber_Type = Unsigned32
_CcMemberNumber_Object = MibTableColumn
ccMemberNumber = _CcMemberNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1, 2),
    _CcMemberNumber_Type()
)
ccMemberNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccMemberNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberNumber.setDescription("An arbitrary value which uniquely identifies the cluster member switch number. It ranges from 1 to ccStatusMaxNumberOfMembers.")


class _CcMemberOperStatus_Type(Integer32):
    """Custom type ccMemberOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CcMemberOperStatus_Type.__name__ = "Integer32"
_CcMemberOperStatus_Object = MibTableColumn
ccMemberOperStatus = _CcMemberOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1, 3),
    _CcMemberOperStatus_Type()
)
ccMemberOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccMemberOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberOperStatus.setDescription("The status of cluster management connectivity between the command switch and a cluster member. Cluster management connectivity is determined by the exchange of cluster management messages between the command switch and a cluster member. A member that has failed to exchange cluster management messages with the command switch is deemed to be inactive. Otherwise, it is deemed to be active.")


class _CcMemberEntityLogicalIndex_Type(Integer32):
    """Custom type ccMemberEntityLogicalIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcMemberEntityLogicalIndex_Type.__name__ = "Integer32"
_CcMemberEntityLogicalIndex_Object = MibTableColumn
ccMemberEntityLogicalIndex = _CcMemberEntityLogicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1, 4),
    _CcMemberEntityLogicalIndex_Type()
)
ccMemberEntityLogicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccMemberEntityLogicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberEntityLogicalIndex.setDescription("The value of entLogicalIndex in the ENTITY-MIB corresponding to this cluster member. Creating an entry in this table creates a corresponding entry in the entLogicalTable in the ENTITY-MIB.")
_CcMemberRowStatus_Type = RowStatus
_CcMemberRowStatus_Object = MibTableColumn
ccMemberRowStatus = _CcMemberRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 2, 1, 1, 5),
    _CcMemberRowStatus_Type()
)
ccMemberRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccMemberRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccMemberRowStatus.setDescription("The status of this conceptual row. A device is added to the cluster of a command switch by creating an entry in this table for the device. The devices currently eligible to be added into the cluster are listed in the ccCandidateTable. An attempt to add a new member may fail. See ccStatusLastFailureAddMember for possible reasons for that failure.")
_CcCandidate_ObjectIdentity = ObjectIdentity
ccCandidate = _CcCandidate_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 3)
)
_CcCandidateTable_Object = MibTable
ccCandidateTable = _CcCandidateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccCandidateTable.setStatus("current")
if mibBuilder.loadTexts:
    ccCandidateTable.setDescription("This table contains one row per cluster candidate, A cluster candidate is a device that is currently eligible to be added to the cluster of a command switch. A device is eligible if it satisfies the following conditions: 1. It supports the cluster management protocol. 2. It is directly connected to an existing cluster member. The entries in this table and the entries in ccMemberTable are mutually exclusive at all times. That is, any device that is a cluster member never shows up in the ccCandidateTable or is never a candidate at the same time . Also, any candidate that shows up in ccCandidateTable should not appear in ccMemberTable.")
_CcCandidateEntry_Object = MibTableRow
ccCandidateEntry = _CcCandidateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 3, 1, 1)
)
ccCandidateEntry.setIndexNames(
    (0, "CISCO-CLUSTER-MIB", "ccCandidateMacAddress"),
)
if mibBuilder.loadTexts:
    ccCandidateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccCandidateEntry.setDescription("An entry pertaining to a single candidate device.")
_CcCandidateMacAddress_Type = MacAddress
_CcCandidateMacAddress_Object = MibTableColumn
ccCandidateMacAddress = _CcCandidateMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 1, 3, 1, 1, 1),
    _CcCandidateMacAddress_Type()
)
ccCandidateMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccCandidateMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    ccCandidateMacAddress.setDescription("The MAC address of a device qualified to to be a cluster member of the command switch cluster.")
_CiscoClusterMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoClusterMIBNotificationsPrefix = _CiscoClusterMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 2)
)
_CiscoClusterMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoClusterMIBNotifications = _CiscoClusterMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 2, 0)
)
_CiscoClusterMIBConformance_ObjectIdentity = ObjectIdentity
ciscoClusterMIBConformance = _CiscoClusterMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3)
)
_CiscoClusterMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoClusterMIBCompliances = _CiscoClusterMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 1)
)
_CiscoClusterMIBGroups_ObjectIdentity = ObjectIdentity
ciscoClusterMIBGroups = _CiscoClusterMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2)
)

# Managed Objects groups

ciscoClusterStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2, 1)
)
ciscoClusterStatusGroup.setObjects(
      *(("CISCO-CLUSTER-MIB", "ccStatusTimeOfLastChange"),
        ("CISCO-CLUSTER-MIB", "ccStatusLastNMSAddMemberTAddress"),
        ("CISCO-CLUSTER-MIB", "ccStatusLastNMSAddMemberTDomain"),
        ("CISCO-CLUSTER-MIB", "ccStatusLastFailureAddMember"),
        ("CISCO-CLUSTER-MIB", "ccStatusMaxNumberOfMembers"),
        ("CISCO-CLUSTER-MIB", "ccStatusMemberOrder"))
)
if mibBuilder.loadTexts:
    ciscoClusterStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoClusterStatusGroup.setDescription("The collection of objects which are used to represent the status of the cluster. These objects are accessible on the command switch.")

ciscoClusterMemberStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2, 2)
)
ciscoClusterMemberStatusGroup.setObjects(
      *(("CISCO-CLUSTER-MIB", "ccStatusClusterName"),
        ("CISCO-CLUSTER-MIB", "ccStatusClusterMode"),
        ("CISCO-CLUSTER-MIB", "ccStatusCommanderTDomain"),
        ("CISCO-CLUSTER-MIB", "ccStatusCommanderTAddress"),
        ("CISCO-CLUSTER-MIB", "ccStatusCommanderMacAddress"))
)
if mibBuilder.loadTexts:
    ciscoClusterMemberStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoClusterMemberStatusGroup.setDescription("The collection of objects which are used to represent the status of the cluster. These objects are accessible on the cluster members and the command switch.")

ciscoClusterMemberGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2, 3)
)
ciscoClusterMemberGroup.setObjects(
      *(("CISCO-CLUSTER-MIB", "ccMemberOperStatus"),
        ("CISCO-CLUSTER-MIB", "ccMemberNumber"),
        ("CISCO-CLUSTER-MIB", "ccMemberEntityLogicalIndex"),
        ("CISCO-CLUSTER-MIB", "ccMemberRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoClusterMemberGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoClusterMemberGroup.setDescription("The collection of objects which are used to represent the members of a cluster. These objects are accessible on the command switch only.")

ciscoClusterCandidateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2, 4)
)
ciscoClusterCandidateGroup.setObjects(
    ("CISCO-CLUSTER-MIB", "ccCandidateMacAddress")
)
if mibBuilder.loadTexts:
    ciscoClusterCandidateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoClusterCandidateGroup.setDescription("The collection of objects which are used to represent cluster candidates. These objects are accessible on the command switch only.")


# Notification objects

ccStatusMemberStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 2, 0, 1)
)
ccStatusMemberStatusChange.setObjects(
    ("CISCO-CLUSTER-MIB", "ccMemberOperStatus")
)
if mibBuilder.loadTexts:
    ccStatusMemberStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccStatusMemberStatusChange.setDescription(" A cluster member status change notification is generated whenever the value of any instance of ccClusterMemberOperStatus changes after the member is completely added to the cluster.")


# Notifications groups

ciscoClusterNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 2, 5)
)
ciscoClusterNotificationGroup.setObjects(
    ("CISCO-CLUSTER-MIB", "ccStatusMemberStatusChange")
)
if mibBuilder.loadTexts:
    ciscoClusterNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoClusterNotificationGroup.setDescription("The collection of notifications defined for the cluster candidates.")


# Agent capabilities


# Module compliance

ciscoClusterCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 1, 1)
)
ciscoClusterCompliance.setObjects(
      *(("CISCO-CLUSTER-MIB", "ciscoClusterStatusGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterMemberStatusGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterMemberGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterCandidateGroup"))
)
if mibBuilder.loadTexts:
    ciscoClusterCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoClusterCompliance.setDescription("The compliance statement for the CLUSTER MIB.")

ciscoClusterComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 134, 3, 1, 2)
)
ciscoClusterComplianceRev1.setObjects(
      *(("CISCO-CLUSTER-MIB", "ciscoClusterStatusGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterMemberStatusGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterMemberGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterCandidateGroup"),
        ("CISCO-CLUSTER-MIB", "ciscoClusterNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoClusterComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoClusterComplianceRev1.setDescription("The compliance statement for the CLUSTER MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CLUSTER-MIB",
    **{"ciscoClusterMIB": ciscoClusterMIB,
       "ciscoClusterMIBObjects": ciscoClusterMIBObjects,
       "ccStatus": ccStatus,
       "ccStatusClusterName": ccStatusClusterName,
       "ccStatusClusterMode": ccStatusClusterMode,
       "ccStatusCommanderTDomain": ccStatusCommanderTDomain,
       "ccStatusCommanderTAddress": ccStatusCommanderTAddress,
       "ccStatusCommanderMacAddress": ccStatusCommanderMacAddress,
       "ccStatusTimeOfLastChange": ccStatusTimeOfLastChange,
       "ccStatusLastNMSAddMemberTDomain": ccStatusLastNMSAddMemberTDomain,
       "ccStatusLastNMSAddMemberTAddress": ccStatusLastNMSAddMemberTAddress,
       "ccStatusLastFailureAddMember": ccStatusLastFailureAddMember,
       "ccStatusMaxNumberOfMembers": ccStatusMaxNumberOfMembers,
       "ccStatusMemberOrder": ccStatusMemberOrder,
       "ccMember": ccMember,
       "ccMemberTable": ccMemberTable,
       "ccMemberEntry": ccMemberEntry,
       "ccMemberMacAddress": ccMemberMacAddress,
       "ccMemberNumber": ccMemberNumber,
       "ccMemberOperStatus": ccMemberOperStatus,
       "ccMemberEntityLogicalIndex": ccMemberEntityLogicalIndex,
       "ccMemberRowStatus": ccMemberRowStatus,
       "ccCandidate": ccCandidate,
       "ccCandidateTable": ccCandidateTable,
       "ccCandidateEntry": ccCandidateEntry,
       "ccCandidateMacAddress": ccCandidateMacAddress,
       "ciscoClusterMIBNotificationsPrefix": ciscoClusterMIBNotificationsPrefix,
       "ciscoClusterMIBNotifications": ciscoClusterMIBNotifications,
       "ccStatusMemberStatusChange": ccStatusMemberStatusChange,
       "ciscoClusterMIBConformance": ciscoClusterMIBConformance,
       "ciscoClusterMIBCompliances": ciscoClusterMIBCompliances,
       "ciscoClusterCompliance": ciscoClusterCompliance,
       "ciscoClusterComplianceRev1": ciscoClusterComplianceRev1,
       "ciscoClusterMIBGroups": ciscoClusterMIBGroups,
       "ciscoClusterStatusGroup": ciscoClusterStatusGroup,
       "ciscoClusterMemberStatusGroup": ciscoClusterMemberStatusGroup,
       "ciscoClusterMemberGroup": ciscoClusterMemberGroup,
       "ciscoClusterCandidateGroup": ciscoClusterCandidateGroup,
       "ciscoClusterNotificationGroup": ciscoClusterNotificationGroup}
)
