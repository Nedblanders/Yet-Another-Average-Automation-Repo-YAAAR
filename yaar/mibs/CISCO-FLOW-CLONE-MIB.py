# SNMP MIB module (CISCO-FLOW-CLONE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FLOW-CLONE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:59 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoFlowCloneMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765)
)
if mibBuilder.loadTexts:
    ciscoFlowCloneMIB.setRevisions(
        ("2010-07-08 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFlowCloneMIB.setLastUpdated("201010190000Z")
if mibBuilder.loadTexts:
    ciscoFlowCloneMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFlowCloneMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoFlowCloneMIB.setDescription("This MIB module defines objects that manages flow cloning feature. A flow cloning can be described as a hardware or software entity, that is responsible to clone (or duplicate) flows to the specified destination port in the device. These cloned packets will be sent to an external device for a more fine-grained analysis of the flows. A typical application of this MIB module will facilitate cloning media flows. However, by no means does the definition of this MIB module prevents other applications from using it. CLONE PROFILE: ============== At the top level, this MIB module describes the notion of flow cloning. Further descriptive texts in this MIB will use clone profile to describe flow cloning. We can think of clone profile as a container for the traffic flows for which it will clone packets and send out on the specified egress interface. Because a device can support more than one clone profile, this MIB defines cfcCloneProfileTable. TRAFFIC FLOW: ============= At the next level, this MIB module describes the notion of a traffic flow associated with the clone profile. A traffic flow is a unidirectional stream of packets conforming to a classifier.For example, packets having a particular source IP address, destination IP address, protocol type, source port number, and destination port number. CLONE TARGET: ============= A clone target may represent an entity that the system provisions with a clone profile. Clone targets include, but are not necessarily limited to, the system, nodes (i.e., an instance of an operating system), interfaces, VRF instances, and bridge domains. IMPLEMENTATION GUIDANCE ======================= It might seem that the concepts presented by this MIB module lend themselves to a profile-based approach. However, this approach provides the most general abstraction and lends itself to implementations that can fall under two categories: global and per-interface. A global level clone profile will clone the specified flows that are monitored in the whole device. Per interface clone profile will clone the specified flows that are monitored on the specified interface. This MIB module can represent the global level clone profile using the following procedure: o Create a row in the cfcCloneProfileTable having the following attributes. Allocate a value for cfcCloneProfileId and a name for cfcCloneProfileName. For sake of discussion, let's say the value is <X> and the name is 'XYZ'. cfcCloneProfileId = <X> cfcCloneProfileName = <XYZ> . . cfcCloneTargetType = 'system' o Similarly per interface level clone profile implementation can be represented as follows. Create a row in the cfcCloneProfileTable having the following attributes. Allocate a value for cfcCloneProfileId and a name for cfcCloneProfileName. For sake of discussion, let's say the value is <Y> and the name is 'ABC'. cfcCloneProfileId = <Y> cfcCloneProfileName = <ABC> . . cfcCloneTargetType = 'interface' cfcCloneTargetIfIndex = <ifindex> While this example illustrates how an implementation may represent global and per-interface configuration data, it is understood that an implementation may have other requirements. In these cases, use this example as a guide in satisfying these requirements.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CloneProfileIdentifier(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a clone profile."


class CloneFlowIdentifier(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an arbitrary integer-value that uniquely identifies a traffic flow which is associated to a corresponding clone profile."


class CloneProfilePointType(TextualConvention, Integer32):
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
        *(("other", 1),
          ("unknown", 2),
          ("none", 3),
          ("interface", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents a point at which a clone profile sends out the cloned flows: 'other' The implementation of the MIB module using this textual convention does not recognize the profile point. 'unknown' The device is unable to ascertain the point at which the clone profile is sending the cloned traffic flow out. 'none' There is no point at which the clone profile can send cloned flows out. 'interface' The profile point is an interface represented by a row in the ifTable (defined by the IF-MIB [RFC2863]. With the exception of the values 'unknown' and 'none', each definition of a concrete CloneProfilePointType value MUST have a corresponding textual convention for use with the particular type of profile point. To support future extensions, a MIB module SHOULD NOT sub-type the CloneProfilePointType textual convention in an object type definition. However, a compliance statement MAY sub-type it in order to require only a subset of the profile point types for a compliant implementation. Implementations must ensure that CloneProfilePointType objects and any dependent objects (e.g., CloneProfilePointIdentifier objects) are consistent. For example, an implementation must respond with an 'inconsistentValue' error if an attempt is made to modify a CloneProfilePointType object without changing the corresponding CloneProfilePointIdentifier object."
    if mibBuilder.loadTexts:
        reference = "K. McCloghrie and F. Kastenholz, 'The Interfaces Group MIB', RFC-2863, June 2000."


class CloneProfilePointIdentifier(InterfaceIndexOrZero):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This textual convention specifies an ifindex value that identifies a point at which a clone profile sends out the cloned flows. Implementations must ensure that a CloneProfilePointIdentifier object remains consistent with the CloneProfilePointType object providing the context. For example, an implementation must respond with an 'inconsistentValue' error if an attempt is made to modify a CloneProfilePointIdentifier object without changing the corresponding CloneProfilePointType object. The value of a CloneProfilePointIdentifier object MUST BE 0, if the value of CloneProfilePointType object providing the context is 'unknown' or 'none'."


# MIB Managed Objects in the order of their OIDs

_CiscoFlowCloneMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoFlowCloneMIBNotifications = _CiscoFlowCloneMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 0)
)
_CiscoFlowCloneMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFlowCloneMIBObjects = _CiscoFlowCloneMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1)
)
_CfcCloneProfiles_ObjectIdentity = ObjectIdentity
cfcCloneProfiles = _CfcCloneProfiles_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1)
)
_CfcCloneProfileIdNext_Type = CloneProfileIdentifier
_CfcCloneProfileIdNext_Object = MibScalar
cfcCloneProfileIdNext = _CfcCloneProfileIdNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 1),
    _CfcCloneProfileIdNext_Type()
)
cfcCloneProfileIdNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcCloneProfileIdNext.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileIdNext.setDescription("This object specifies a value which is used as an index value for a new clone profile entry in cfcCloneProfileTable. Whenever read, the agent will get the next available non-conflicting value. This is to reduce the probability of errors during creation of new clone profile table entries")
_CfcCloneProfileTable_Object = MibTable
cfcCloneProfileTable = _CfcCloneProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cfcCloneProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileTable.setDescription("This table lists the clone profiles contained by the device.")
_CfcCloneProfileEntry_Object = MibTableRow
cfcCloneProfileEntry = _CfcCloneProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1)
)
cfcCloneProfileEntry.setIndexNames(
    (0, "CISCO-FLOW-CLONE-MIB", "cfcCloneProfileId"),
)
if mibBuilder.loadTexts:
    cfcCloneProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileEntry.setDescription("A peer SNMP entity may create a clone profile by setting an instance of cfcCloneProfileId to the value that is read from cfcCloneProfileIdNext, cfcCloneProfileName to the entry name and an instance of cfcCloneProfileStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may create a clone profile. In these cases, the system must automatically create a row in the cfcCloneProfileTable. A peer SNMP entity may destroy a clone profile by setting the corresponding instance of cfcCloneProfileStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may destroy a clone profile. In these cases, the system must automatically destroy the corresponding row in the cfcCloneProfileTable.")
_CfcCloneProfileId_Type = CloneProfileIdentifier
_CfcCloneProfileId_Object = MibTableColumn
cfcCloneProfileId = _CfcCloneProfileId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 1),
    _CfcCloneProfileId_Type()
)
cfcCloneProfileId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcCloneProfileId.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileId.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a clone profile. An application using this MIB is responsible for making sure these are unique, although the SNMP RowStatus row creation process will help by not allowing it to create conflicting entries. Before creating a new entry, a value for this variable may be obtained by reading cfcCloneProfileIdNext to reduce the probability of a value collision. Observe that the value assigned to a clone profile does not necessarily persist across restarts.")
_CfcCloneProfileStatus_Type = RowStatus
_CfcCloneProfileStatus_Object = MibTableColumn
cfcCloneProfileStatus = _CfcCloneProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 2),
    _CfcCloneProfileStatus_Type()
)
cfcCloneProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileStatus.setDescription("The status of this conceptual row. This object manages creation, modification, and deletion of rows in this table. The following columns must be valid before activating a row: - cfcCloneProfileName - cfcCloneProfileStorageType - cfcCloneTargetType - cfcCloneTargetIfIndex cfcCloneTargetIfIndex is mandatory ONLY if cfcCloneTargetType is specified as 'interface'. Other writable objects in this table may be modified at any time, even while the row is 'active'. The entry may be deleted by setting the value to 'destroy', and if there are any associated traffic flow entries in the corresponding flow tables (cfcFlowIpTable in case of IP flows) they will also be deleted with this operation.")


class _CfcCloneProfileStorageType_Type(StorageType):
    """Custom type cfcCloneProfileStorageType based on StorageType"""
    defaultValue = 2


_CfcCloneProfileStorageType_Type.__name__ = "StorageType"
_CfcCloneProfileStorageType_Object = MibTableColumn
cfcCloneProfileStorageType = _CfcCloneProfileStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 3),
    _CfcCloneProfileStorageType_Type()
)
cfcCloneProfileStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileStorageType.setDescription("This object specifies the memory realization of the row.")


class _CfcCloneProfileName_Type(SnmpAdminString):
    """Custom type cfcCloneProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CfcCloneProfileName_Type.__name__ = "SnmpAdminString"
_CfcCloneProfileName_Object = MibTableColumn
cfcCloneProfileName = _CfcCloneProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 4),
    _CfcCloneProfileName_Type()
)
cfcCloneProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileName.setDescription("This object specifies an arbitrary name that uniquely identifies the clone profile.")
_CfcCloneProfileDescription_Type = SnmpAdminString
_CfcCloneProfileDescription_Object = MibTableColumn
cfcCloneProfileDescription = _CfcCloneProfileDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 5),
    _CfcCloneProfileDescription_Type()
)
cfcCloneProfileDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileDescription.setDescription("This object specifies a human-readable description configured to the clone profile. This object is optional while creating a row in this table and specifies a null string if no description is configured.")
_CfcCloneProfileCreateTime_Type = TimeStamp
_CfcCloneProfileCreateTime_Object = MibTableColumn
cfcCloneProfileCreateTime = _CfcCloneProfileCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 6),
    _CfcCloneProfileCreateTime_Type()
)
cfcCloneProfileCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcCloneProfileCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileCreateTime.setDescription("This object provides the value of sysUpTime when the row was created.")
_CfcCloneProfileFlowCount_Type = Gauge32
_CfcCloneProfileFlowCount_Object = MibTableColumn
cfcCloneProfileFlowCount = _CfcCloneProfileFlowCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 7),
    _CfcCloneProfileFlowCount_Type()
)
cfcCloneProfileFlowCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcCloneProfileFlowCount.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileFlowCount.setUnits("traffic flows")
if mibBuilder.loadTexts:
    cfcCloneProfileFlowCount.setDescription("This object provides the number of traffic flows currently associated with the clone profile.")


class _CfcCloneProfileFlowType_Type(Integer32):
    """Custom type cfcCloneProfileFlowType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("ip", 1)
    )


_CfcCloneProfileFlowType_Type.__name__ = "Integer32"
_CfcCloneProfileFlowType_Object = MibTableColumn
cfcCloneProfileFlowType = _CfcCloneProfileFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 8),
    _CfcCloneProfileFlowType_Type()
)
cfcCloneProfileFlowType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileFlowType.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileFlowType.setDescription("Identifies the type of flows associated with the clone profile. Based on type the corresponding flow table will represent the traffic flows associated with the clone profile. Note that a clone profile can clone only one type of traffic flows. For example, if the cfcCloneProfileFlowType is set to 'ip' than all the IP flows ONLY can be associated (using cfcFlowIpTable) and cloned by this clone profile. New flow types can be added to this based on the requirement and hardware or software capability. For each new cfcCloneProfileFlowType defined in cfcCloneProfileTable a separate table can be added to this MIB to hold the corresponding flow entries. The following types of flows are supported: 'ip' IP flows are associated with this clone profile.")


class _CfcCloneTargetType_Type(Integer32):
    """Custom type cfcCloneTargetType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("system", 2),
          ("interface", 3))
    )


_CfcCloneTargetType_Type.__name__ = "Integer32"
_CfcCloneTargetType_Object = MibTableColumn
cfcCloneTargetType = _CfcCloneTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 9),
    _CfcCloneTargetType_Type()
)
cfcCloneTargetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneTargetType.setDescription("This object specifies the clone profile target. Following targets are supported today 'other' The implementation of the MIB module using this textual convention does not recognize the clone profile target. 'system' The clone profile target is global or the entire system. 'interface' The clone profile target is an interface represented by a row in the ifTable defined by the IF-MIB [RFC2863].")


class _CfcCloneTargetIfIndex_Type(Integer32):
    """Custom type cfcCloneTargetIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CfcCloneTargetIfIndex_Type.__name__ = "Integer32"
_CfcCloneTargetIfIndex_Object = MibTableColumn
cfcCloneTargetIfIndex = _CfcCloneTargetIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 10),
    _CfcCloneTargetIfIndex_Type()
)
cfcCloneTargetIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneTargetIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneTargetIfIndex.setDescription("This object specifies the ifindex of an interface over which traffic flow to be cloned is received or transmitted. The interface may be physical or virtual. The value of a cfcCloneTargetIfIndex object MUST BE 0 if the value of the cfcCloneTargetType object providing the context is 'system' or 'other'.")
_CfcCloneProfileEgressIfType_Type = CloneProfilePointType
_CfcCloneProfileEgressIfType_Object = MibTableColumn
cfcCloneProfileEgressIfType = _CfcCloneProfileEgressIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 11),
    _CfcCloneProfileEgressIfType_Type()
)
cfcCloneProfileEgressIfType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileEgressIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileEgressIfType.setDescription("This object specifies the type of port/interface configured to the clone profile.")
_CfcCloneProfileEgressIf_Type = CloneProfilePointIdentifier
_CfcCloneProfileEgressIf_Object = MibTableColumn
cfcCloneProfileEgressIf = _CfcCloneProfileEgressIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 2, 1, 12),
    _CfcCloneProfileEgressIf_Type()
)
cfcCloneProfileEgressIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcCloneProfileEgressIf.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileEgressIf.setDescription("This object specifies the ifindex of an interface that is configured to the corresponding clone profile. All the flows configured within this profile set will be cloned to this interface.")
_CfcCloneProfileTableChanged_Type = TimeStamp
_CfcCloneProfileTableChanged_Object = MibScalar
cfcCloneProfileTableChanged = _CfcCloneProfileTableChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 1, 3),
    _CfcCloneProfileTableChanged_Type()
)
cfcCloneProfileTableChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcCloneProfileTableChanged.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileTableChanged.setDescription("This object provides the value of sysUpTime the last time the device created or destroyed a row in cfcCloneProfileTable.")
_CfcFlows_ObjectIdentity = ObjectIdentity
cfcFlows = _CfcFlows_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2)
)
_CfcFlowIpTable_Object = MibTable
cfcFlowIpTable = _CfcFlowIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cfcFlowIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpTable.setDescription("This table lists the IP traffic flows that are cloned by corresponding clone profile supported by the device. This table has an expansion dependent relationship on the cfcCloneProfileTable, containing zero or more rows for each clone profile. Below is an example, where multiple IP flows are associated with the single clone profile. +----------------------------+ | cfcFlowIpTable | | | +----------------------+ +--------------------------------+ | cfcCloneProfileId = 3----->| +-------------------------+ | +----------------------+ | | cfcCloneProfileId = 3 | | | | cfcFlowIndex = 3 | | | +-------------------------+ | | +-------------------------+ | | | cfcCloneProfileId = 3 | | | | cfcFlowIndex = 5 | | | +-------------------------+ | | : | | : | | +-------------------------+ | | | cfcCloneProfileId = 3 | | | | cfcFlowIndex = 10 | | | +-------------------------+ | +--------------------------------+ | | +----------------------+ +--------------------------------+ | cfcCloneProfileId = 4----->| +-------------------------+ | +----------------------+ | | cfcCloneProfileId = 4 | | | | cfcFlowIndex = 2 | | | +-------------------------+ | | +-------------------------+ | | | cfcCloneProfileId = 4 | | | | cfcFlowIndex = 6 | | | +-------------------------+ | | : | | : | | +-------------------------+ | | | cfcCloneProfileId = 4 | | | | cfcFlowIndex = 7 | | | +-------------------------+ | +--------------------------------+")
_CfcFlowIpEntry_Object = MibTableRow
cfcFlowIpEntry = _CfcFlowIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1)
)
cfcFlowIpEntry.setIndexNames(
    (0, "CISCO-FLOW-CLONE-MIB", "cfcCloneProfileId"),
    (0, "CISCO-FLOW-CLONE-MIB", "cfcFlowIndex"),
)
if mibBuilder.loadTexts:
    cfcFlowIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpEntry.setDescription("An entry describes a IP traffic flow that are cloned by the corresponding clone profile. The device creates a row in the cfcFlowIpTable when a IP flow is associated with a clone profile to clone the monitored flows and send it to the configured egress interface. Likewise, the device destroys a row in the cfcFlowIpTable when a traffic flow disassociated with a clone profile. Note that the corresponding clone profile must make sure cfcCloneProfileFlowType is set to 'IP' before creating an entry in this table else the creation will fail.")
_CfcFlowIndex_Type = CloneFlowIdentifier
_CfcFlowIndex_Object = MibTableColumn
cfcFlowIndex = _CfcFlowIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 1),
    _CfcFlowIndex_Type()
)
cfcFlowIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfcFlowIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIndex.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a configured traffic flow within a clone profile. While adding an entry in this table, application is responsible for making sure these are unique, although the SNMP RowStatus row creation process will help by not allowing it to create conflicting entries. Observe that the value assigned to a traffic flow does not necessarily persist across restarts or the removal-insertion of a physical entity supporting clone profile(s).")
_CfcFlowIpStatus_Type = RowStatus
_CfcFlowIpStatus_Object = MibTableColumn
cfcFlowIpStatus = _CfcFlowIpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 2),
    _CfcFlowIpStatus_Type()
)
cfcFlowIpStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpStatus.setDescription("The status of this conceptual row. This object manages creation, and deletion of rows in this table. The following columns must be valid before activating a row: - cfcFlowIpStorageType - cfcFlowIpAddrSrcType - cfcFlowIpAddrSrc - cfcFlowIpAddrDstType - cfcFlowIpAddrDst Once the row is active, object in this table can not be modified at any time. The entry may be deleted by setting the value to 'destroy'.")


class _CfcFlowIpStorageType_Type(StorageType):
    """Custom type cfcFlowIpStorageType based on StorageType"""
    defaultValue = 2


_CfcFlowIpStorageType_Type.__name__ = "StorageType"
_CfcFlowIpStorageType_Object = MibTableColumn
cfcFlowIpStorageType = _CfcFlowIpStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 3),
    _CfcFlowIpStorageType_Type()
)
cfcFlowIpStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpStorageType.setDescription("This object specifies the memory realization of the row.")
_CfcFlowIpAddrSrcType_Type = InetAddressType
_CfcFlowIpAddrSrcType_Object = MibTableColumn
cfcFlowIpAddrSrcType = _CfcFlowIpAddrSrcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 4),
    _CfcFlowIpAddrSrcType_Type()
)
cfcFlowIpAddrSrcType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpAddrSrcType.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpAddrSrcType.setDescription("This object specifies the type of IP address indicated by the corresponding instances of cfcFlowIpAddrSrc.")
_CfcFlowIpAddrSrc_Type = InetAddress
_CfcFlowIpAddrSrc_Object = MibTableColumn
cfcFlowIpAddrSrc = _CfcFlowIpAddrSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 5),
    _CfcFlowIpAddrSrc_Type()
)
cfcFlowIpAddrSrc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpAddrSrc.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpAddrSrc.setDescription("This object specifies the source IP address of the corresponding traffic flow. This address will be of the type specified in cfcFlowIpAddrSrcType.")
_CfcFlowIpAddrDstType_Type = InetAddressType
_CfcFlowIpAddrDstType_Object = MibTableColumn
cfcFlowIpAddrDstType = _CfcFlowIpAddrDstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 6),
    _CfcFlowIpAddrDstType_Type()
)
cfcFlowIpAddrDstType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpAddrDstType.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpAddrDstType.setDescription("This object specifies the type of IP address indicated by the corresponding instances of cfcFlowIpAddrDst.")
_CfcFlowIpAddrDst_Type = InetAddress
_CfcFlowIpAddrDst_Object = MibTableColumn
cfcFlowIpAddrDst = _CfcFlowIpAddrDst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 7),
    _CfcFlowIpAddrDst_Type()
)
cfcFlowIpAddrDst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfcFlowIpAddrDst.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpAddrDst.setDescription("This object specifies the destination IP address of the corresponding traffic flow. This address will be of the type specified in cfcFlowIpAddrDstType.")
_CfcFlowIpCreateTime_Type = TimeStamp
_CfcFlowIpCreateTime_Object = MibTableColumn
cfcFlowIpCreateTime = _CfcFlowIpCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 2, 1, 1, 8),
    _CfcFlowIpCreateTime_Type()
)
cfcFlowIpCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFlowIpCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowIpCreateTime.setDescription("This object provides the value of sysUpTime when the row was created.")
_CfcFlowStats_ObjectIdentity = ObjectIdentity
cfcFlowStats = _CfcFlowStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 3)
)
_CfcFlowStatsTable_Object = MibTable
cfcFlowStatsTable = _CfcFlowStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cfcFlowStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowStatsTable.setDescription("This table contains data relating to the collection of statistics for the flows cloned by the corresponding clone profiles supported by the device. This table has a sparse dependent relationship on the flow tables, containing a row for each row in the flow table (cfcFlowIpTable in case of IP flows) for which the device is actively cloning the packets.")
_CfcFlowStatsEntry_Object = MibTableRow
cfcFlowStatsEntry = _CfcFlowStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 3, 1, 1)
)
cfcFlowStatsEntry.setIndexNames(
    (0, "CISCO-FLOW-CLONE-MIB", "cfcCloneProfileId"),
    (0, "CISCO-FLOW-CLONE-MIB", "cfcFlowIndex"),
)
if mibBuilder.loadTexts:
    cfcFlowStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowStatsEntry.setDescription("An entry contains collection of statistics for a corresponding traffic flow. The device creates a row in the cfcFlowStatsTable when a clone profile is configured with a traffic flow and actively cloning the packets of that flow to the specified egress interface. Likewise, the device destroys a row in the cfcFlowStatsTable when the corresponding flow is removed from the clone profile.")
_CfcFlowPkts_Type = Counter64
_CfcFlowPkts_Object = MibTableColumn
cfcFlowPkts = _CfcFlowPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 3, 1, 1, 1),
    _CfcFlowPkts_Type()
)
cfcFlowPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFlowPkts.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cfcFlowPkts.setDescription("This object provides the total number of packets that are cloned for a traffic flow by the corresponding clone profile.")
_CfcFlowOctets_Type = Counter64
_CfcFlowOctets_Object = MibTableColumn
cfcFlowOctets = _CfcFlowOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 1, 3, 1, 1, 2),
    _CfcFlowOctets_Type()
)
cfcFlowOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfcFlowOctets.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cfcFlowOctets.setDescription("This object provides the total number of octets contained by the packets that are cloned for a traffic flow by the corresponding clone profile.")
_CiscoFlowCloneMIBConformance_ObjectIdentity = ObjectIdentity
ciscoFlowCloneMIBConformance = _CiscoFlowCloneMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2)
)
_CiscoFlowCloneMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFlowCloneMIBCompliances = _CiscoFlowCloneMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 1)
)
_CiscoFlowCloneMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFlowCloneMIBGroups = _CiscoFlowCloneMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 2)
)

# Managed Objects groups

cfcCloneProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 2, 1)
)
cfcCloneProfileGroup.setObjects(
      *(("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileIdNext"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileStatus"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileStorageType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileName"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileDescription"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileCreateTime"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileFlowCount"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileFlowType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneTargetType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneTargetIfIndex"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileEgressIfType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileEgressIf"),
        ("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileTableChanged"))
)
if mibBuilder.loadTexts:
    cfcCloneProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcCloneProfileGroup.setDescription("This group contains objects describing clone profiles.")

cfcFlowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 2, 2)
)
cfcFlowGroup.setObjects(
      *(("CISCO-FLOW-CLONE-MIB", "cfcFlowIpStatus"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpStorageType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpAddrSrcType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpAddrSrc"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpAddrDstType"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpAddrDst"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowIpCreateTime"))
)
if mibBuilder.loadTexts:
    cfcFlowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowGroup.setDescription("This group contains objects describing traffic flows.")

cfcFlowStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 2, 3)
)
cfcFlowStatsGroup.setObjects(
      *(("CISCO-FLOW-CLONE-MIB", "cfcFlowPkts"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowOctets"))
)
if mibBuilder.loadTexts:
    cfcFlowStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfcFlowStatsGroup.setDescription("This group contains objects describing traffic flow metrics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCloneFlowCompliance01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 765, 2, 1, 1)
)
ciscoCloneFlowCompliance01.setObjects(
      *(("CISCO-FLOW-CLONE-MIB", "cfcCloneProfileGroup"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowGroup"),
        ("CISCO-FLOW-CLONE-MIB", "cfcFlowStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCloneFlowCompliance01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCloneFlowCompliance01.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-FLOW-CLONE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FLOW-CLONE-MIB",
    **{"CloneProfileIdentifier": CloneProfileIdentifier,
       "CloneFlowIdentifier": CloneFlowIdentifier,
       "CloneProfilePointType": CloneProfilePointType,
       "CloneProfilePointIdentifier": CloneProfilePointIdentifier,
       "ciscoFlowCloneMIB": ciscoFlowCloneMIB,
       "ciscoFlowCloneMIBNotifications": ciscoFlowCloneMIBNotifications,
       "ciscoFlowCloneMIBObjects": ciscoFlowCloneMIBObjects,
       "cfcCloneProfiles": cfcCloneProfiles,
       "cfcCloneProfileIdNext": cfcCloneProfileIdNext,
       "cfcCloneProfileTable": cfcCloneProfileTable,
       "cfcCloneProfileEntry": cfcCloneProfileEntry,
       "cfcCloneProfileId": cfcCloneProfileId,
       "cfcCloneProfileStatus": cfcCloneProfileStatus,
       "cfcCloneProfileStorageType": cfcCloneProfileStorageType,
       "cfcCloneProfileName": cfcCloneProfileName,
       "cfcCloneProfileDescription": cfcCloneProfileDescription,
       "cfcCloneProfileCreateTime": cfcCloneProfileCreateTime,
       "cfcCloneProfileFlowCount": cfcCloneProfileFlowCount,
       "cfcCloneProfileFlowType": cfcCloneProfileFlowType,
       "cfcCloneTargetType": cfcCloneTargetType,
       "cfcCloneTargetIfIndex": cfcCloneTargetIfIndex,
       "cfcCloneProfileEgressIfType": cfcCloneProfileEgressIfType,
       "cfcCloneProfileEgressIf": cfcCloneProfileEgressIf,
       "cfcCloneProfileTableChanged": cfcCloneProfileTableChanged,
       "cfcFlows": cfcFlows,
       "cfcFlowIpTable": cfcFlowIpTable,
       "cfcFlowIpEntry": cfcFlowIpEntry,
       "cfcFlowIndex": cfcFlowIndex,
       "cfcFlowIpStatus": cfcFlowIpStatus,
       "cfcFlowIpStorageType": cfcFlowIpStorageType,
       "cfcFlowIpAddrSrcType": cfcFlowIpAddrSrcType,
       "cfcFlowIpAddrSrc": cfcFlowIpAddrSrc,
       "cfcFlowIpAddrDstType": cfcFlowIpAddrDstType,
       "cfcFlowIpAddrDst": cfcFlowIpAddrDst,
       "cfcFlowIpCreateTime": cfcFlowIpCreateTime,
       "cfcFlowStats": cfcFlowStats,
       "cfcFlowStatsTable": cfcFlowStatsTable,
       "cfcFlowStatsEntry": cfcFlowStatsEntry,
       "cfcFlowPkts": cfcFlowPkts,
       "cfcFlowOctets": cfcFlowOctets,
       "ciscoFlowCloneMIBConformance": ciscoFlowCloneMIBConformance,
       "ciscoFlowCloneMIBCompliances": ciscoFlowCloneMIBCompliances,
       "ciscoCloneFlowCompliance01": ciscoCloneFlowCompliance01,
       "ciscoFlowCloneMIBGroups": ciscoFlowCloneMIBGroups,
       "cfcCloneProfileGroup": cfcCloneProfileGroup,
       "cfcFlowGroup": cfcFlowGroup,
       "cfcFlowStatsGroup": cfcFlowStatsGroup}
)
