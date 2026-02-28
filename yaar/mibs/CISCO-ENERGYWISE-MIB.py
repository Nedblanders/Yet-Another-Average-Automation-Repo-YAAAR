# SNMP MIB module (CISCO-ENERGYWISE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENERGYWISE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:26 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(entPhysicalIndex,
 entityMIBObjects) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entityMIBObjects")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoEnergywiseMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683)
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIB.setRevisions(
        ("2010-07-09 00:00",
         "2010-03-26 00:00",
         "2009-11-22 00:00",
         "2009-10-21 00:00",
         "2009-05-20 00:00",
         "2009-05-08 00:00",
         "2009-01-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIB.setLastUpdated("201007090000Z")
if mibBuilder.loadTexts:
    ciscoEnergywiseMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnergywiseMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnergywiseMIB.setDescription("The MIB is used to manage and optimize power usage in networks. Cisco EnergyWise is a specification of data, discovery and protocols for managing power on and between network devices. An entity is Cisco EnergyWise compatible, if it complies with Cisco EnergyWise specification. A Cisco EnergyWise entity is characterized by the power related attributes of a physical entity present in ENTITY-MIB. Cisco EnergyWise solves the problem of Network Power Management. One of goals of Cisco EnergyWise is to manage power on network level. Some solutions in FCAPS have focused on managing a single element but Cisco EnergyWise provides the capability to handle the management of a network of devices, as well as a single device. Concepts and Definitions: ========================= Cisco EnergyWise Entity: A physical entity that is part of the network that provides power or draws power from another part of the network. Cisco EnergyWise Level: A uniform way to classify power settings on an EnergyWise entity. Levels are guidelines for the manufacturers of entity (e.g., shut, hibernate, sleep, standby). Cisco EnergyWise Usage: The consumption of power by a Cisco EnergyWise entity in watts. Current The current power consumption by an Cisco EnergyWise entity. Provisioned The maximum power a Cisco EnergyWise entity can draw in the current level. Usage Vector A vector 0..10 representing the maximum power a Cisco EnergyWise entity can draw at each level. Delta Vector This defines a vector 0..10 representing the difference between the Current and Usage Vector for each level. Cisco EnergyWise Entity Power Unit: This is used to represent smaller or larger quantities of Cisco EnergyWise usage and conforms to the standard prefixes for the SI (System International) units of measure. The value represents an exponent of 10. For example, if current usage of an EnergyWise entity is 3, it could be 3 W, 3 mW, 3 KW, 3 MW depending on the value of Cisco EnergyWise power unit, i.e. 0, -3, 3, or 6 respectively. Cisco EnergyWise Domain: A collection of entities that is divided into manageable sets. Switch, IP phones, IP cameras, lighting controllers can be Cisco EnergyWise entities, all part of a domain. A domain can contain multiple devices. Cisco EnergyWise Entity Importance: The importance attribute of an entity enables the management station to differentiate other Cisco EnergyWise entities in the domain with a different business context. This also provides a choice to the administrators to manage power in context of importance. For example, assuming we have 2 phones deployed in a enterprise. One phone is in a shared spare office and one used by trader generating lot of money as part of core business of enterprise. This clearly demonstrates that the phone used by trader is more important than the phone used in the spare office. Nanny Vector: A vector of bits, representing different features (E.g., sleep, wakeup, shutdown) supported on a Cisco EnergyWise entity. Setting of some of the features on the Cisco EnergyWise entity can be managed by itself, but for some others, a parent has to nanny. Nanny: An EnergyWise entity acts on behalf of another another Cisco EnergyWise entity. Cisco EnergyWise Parent: A Cisco EnergyWise entity that does not have a nanny vector. This entity can manage all its power setting for itself as well as for Cisco EnergyWise entities contained in it. The contained in relationship is same as defined in ENTITY-MIB. Cisco EnergyWise Child: A Cisco EnergyWise entity that has a nanny vector. It requires a Cisco EnergyWise parent to serve as nanny. Depending on the nanny vector a Cisco EnergyWise child can be fully or partially managed. Cisco EnergyWise Neighbor: A Cisco EnergyWise entity to which Cisco EnergyWise protocol events can be forwarded to. An entity can either discover a neighbor using a discovery protocol, or the neighbor can be configured as a static neighbor by the Management station. A Cisco EnergyWise parent may also nanny a Cisco EnergyWise neighbor. For example, A Cisco EnergyWise compatible entity like an IP phone, connected to a port on the switch, can provide a nanny vector to the switch to serve as a nanny. Cisco EnergyWise Proxy: A device attached to a port that does not understand the Cisco EnergyWise protocol, but has the provision to manage power through network APIs or a proprietary protocol. A Proxy is always configured on a port. It allows the Cisco EnergyWise protocol to be used with other non networking devices that draw power indirectly. For example, a Lutron controller (building lighting controller) is a nonnetworking device which does not understand Cisco EnergyWise protocol. However, it runs a proprietary BACNET protocol. The following diagram represents the relationship between cewEntTable and cewNeighborTable, cewEntTable and cewProxyTable. Points to a --------------------- nbr entry for --------------------- | EntPhyIdx | NbrId | which it does | NbrId | Name | --------------------- Nanny --------------------- | 101 | 1 |----------------->| 1 | IP-Phone1 | --------------------- --------------------- | 102 | 0 | | 2 | Switch1 | --------------------- --------------------- | 103 | 3 |----------------->| 3 | IP-Phone2 | --------------------- --------------------- | 104 | 0 |---------- | | | --------------------- | --------------------- | 105 | 0 |----- | | | | --------------------- | | --------------------- | | Points to proxy | | ----------------------------- entry configured | | | EntPhyIdx | PrxyId | Name | on this port. | | ----------------------------- | |-->| 104 | 1 | LC1 | | ----------------------------- | | | | | | ----------------------------- -------> | 105 | 3 | BL2 | ----------------------------- | | | | ----------------------------- Cisco EnergyWise Event: It is a policy that can be either configured on a Cisco EnergyWise entity or received from other Cisco EnergyWise entities. Using this, a Cisco EnergyWise entity can adjust its power settings according to some criteria, typically time. For example, a Management station can configure an EnergyWise event on a switch to control devices in branch offices, to go to power level standby at 8pm and power level full at 7am. Cisco Energywise Query: It is a Cisco Energywise CLI used to get power information from the entire Energywise Domain. Queries are delivered, hop by hop, through the Domain using the established neighbor information. Authentication is by the domain's shared secret, and only authenticated queries can be sent to EndPoints. EnergyWise supports various kinds of queries, including set, collect, sum and delta. set: changes or turns off power usage levels collect: retrieves power usage information (in watts) from the cloud. sum: aggregates power information across multiple Members and Endpoints. delta: runs what if calculations. Cisco EnergyWise Neighbor Id : The Cisco EnergyWise Neighbor's unique Id is made up of two parts:- UDI: Unique Device Indentification of the Cisco EnergyWise Neighbor. EntPhysicalIndex: The Entity Physical Index of the Cisco EnergyWise Neighbor. A combination of these two values provide a unique Id for the Cisco EnergyWise Neighbor.")


# Types definitions


# TEXTUAL-CONVENTIONS



class EnergywiseLevel(TextualConvention, Integer32):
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("shut", 1),
          ("hibernate", 2),
          ("sleep", 3),
          ("standby", 4),
          ("ready", 5),
          ("low", 6),
          ("frugal", 7),
          ("medium", 8),
          ("reduced", 9),
          ("high", 10),
          ("full", 11))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer value that represents the value of Cisco EnergyWise entity level, a power setting at which a Cisco EnergyWise entity uses power. shut(1) : An off state. No entity features are available. The entity is unavailable. No power is being consumed. hibernate(2): No entity features are available. The entity may be available but the time for availability is longer than sleep. Minimal, nearly zero, or zero power is consumed. sleep(3) : No entity features are available. The entity may be available but the time for availability is longer than standby. Minimal power is consumed. standby(4) : Indicates some entity features may not be available. The entity may be available but the time for availability is longer than ready. Minimal power is consumed. ready(5) : Indicates some entity features may not be available. The entity itself may be available but their may be a time delay for availability. Low or less power is consumed. low(6) : Indicates some features may not be available and the entity has taken measures/options to provide less than frugal usage. frugal(7) : Indicates some features may not be available and the entity has taken measures/options to provide less than medium usage. medium(8) : Indicates all entity features are available but the entity has taken measures/options to provide less than reduced usage. reduced(9) : Indicates all entity features are available but the entity has taken measures/options to provide less than high usage. high(10) : Indicates all entity features are available and power consumption is less than full. full(11) : Indicates all entity features are available and the entity is consuming the highest power."


class EnergywiseId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "A unique identifier for the Cisco EnergyWise entity in the Cisco EnergyWise domain. Implementation must make sure that the ID for each entity should be unique among all entities within the Cisco EnergyWise domain. For example, for Cisco entities, ID is based on UDI. where UDI consists of: PID - Product Identifier VID - Version Identifier SN - Serial Number."


class EnergywisePowerUnits(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-24, 24),
    )

    if mibBuilder.loadTexts:
        description = "An integer value that represents the units used to measure the power. The units are expressed in watts."


class EnergywiseKeywordList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A list of keywords. If multiple keywords are present, then this string will contain all the keywords separated by ',' character. For example, If a Cisco EnergyWise entity is tagged with keywords 'building' and 'lobby', then the keyword list will be 'building,lobby'."


# MIB Managed Objects in the order of their OIDs

_CiscoEnergywiseMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoEnergywiseMIBNotifs = _CiscoEnergywiseMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0)
)
_CiscoEnergywiseMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEnergywiseMIBObjects = _CiscoEnergywiseMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1)
)
_CewDeviceId_Type = EnergywiseId
_CewDeviceId_Object = MibScalar
cewDeviceId = _CewDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 1),
    _CewDeviceId_Type()
)
cewDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    cewDeviceId.setDescription("This object indicates the Cisco EnergyWise identifier assigned to the device.")
_CewDeviceNeighborCount_Type = Gauge32
_CewDeviceNeighborCount_Object = MibScalar
cewDeviceNeighborCount = _CewDeviceNeighborCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 2),
    _CewDeviceNeighborCount_Type()
)
cewDeviceNeighborCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewDeviceNeighborCount.setStatus("current")
if mibBuilder.loadTexts:
    cewDeviceNeighborCount.setUnits("neighbors")
if mibBuilder.loadTexts:
    cewDeviceNeighborCount.setDescription("This object indicates the current number of neighbors.")
_CewDomainName_Type = SnmpAdminString
_CewDomainName_Object = MibScalar
cewDomainName = _CewDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 3),
    _CewDomainName_Type()
)
cewDomainName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cewDomainName.setDescription("This object specifies the domain name of the Cisco EnergyWise entity. This object specifies a null string if no domain name is configured. If write access is implemented for an instance of cewDomainName, and a value is written into the instance, the agent must retain the supplied value in the cewDomainName instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewMaxImportance_Type = Gauge32
_CewMaxImportance_Object = MibScalar
cewMaxImportance = _CewMaxImportance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 4),
    _CewMaxImportance_Type()
)
cewMaxImportance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewMaxImportance.setStatus("current")
if mibBuilder.loadTexts:
    cewMaxImportance.setUnits("importance")
if mibBuilder.loadTexts:
    cewMaxImportance.setDescription("This object indicates the maximum importance value among all the Cisco EnergyWise entities in the domain.")
_CewMaxImportanceId_Type = EnergywiseId
_CewMaxImportanceId_Object = MibScalar
cewMaxImportanceId = _CewMaxImportanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 5),
    _CewMaxImportanceId_Type()
)
cewMaxImportanceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewMaxImportanceId.setStatus("current")
if mibBuilder.loadTexts:
    cewMaxImportanceId.setDescription("This object indicates the Cisco EnergyWise identifier of the Cisco EnergyWise entity having maximum importance in the domain.")
_CewEntTable_Object = MibTable
cewEntTable = _CewEntTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6)
)
if mibBuilder.loadTexts:
    cewEntTable.setStatus("current")
if mibBuilder.loadTexts:
    cewEntTable.setDescription("This table lists Cisco EnergyWise entities. This table has a sparse dependent relationship on the entPhysicalTable, where this table contains a row for each physical entity that is Cisco EnergyWise compliant.")
_CewEntEntry_Object = MibTableRow
cewEntEntry = _CewEntEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1)
)
cewEntEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cewEntEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEntry.setDescription("An entry describes attributes of a Cisco EnergyWise entity. Whenever the device creates/destroys a Cisco EnergyWise compliant entity, the device creates/destroys a row in the cewEntTable.")


class _CewEntNannyVector_Type(Bits):
    """Custom type cewEntNannyVector based on Bits"""
    namedValues = NamedValues(
        *(("powerWakeUp", 0),
          ("powerLevel1", 1),
          ("powerLevel2", 2),
          ("powerLevel3", 3),
          ("powerLevel4", 4),
          ("powerLevel5", 5),
          ("powerLevel6", 6),
          ("powerLevel7", 7),
          ("powerLevel8", 8),
          ("powerLevel9", 9),
          ("powerLevel10", 10),
          ("powerLevel11", 11),
          ("powerShutNWakeUp", 12),
          ("powerUsage", 13),
          ("powerImportance", 14))
    )

_CewEntNannyVector_Type.__name__ = "Bits"
_CewEntNannyVector_Object = MibTableColumn
cewEntNannyVector = _CewEntNannyVector_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 1),
    _CewEntNannyVector_Type()
)
cewEntNannyVector.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntNannyVector.setStatus("current")
if mibBuilder.loadTexts:
    cewEntNannyVector.setDescription("This object indicates the nanny vector of the current Cisco EnergyWise entity. powerWakeUp(0): Feature to wake up a Cisco EnergyWise entity. powerLevel1(1): Feature to set to power level 1(shut). powerLevel2(2): Feature to set to power level 2(hibernate). powerLevel3(3): Feature to set to power level 3(sleep). powerLevel4(4): Feature to set to power level 4(standby) powerLevel5(5): Feature to set to power level 5(ready). powerLevel6(6): Feature to set to power level 6(low). powerLevel7(7): Feature to set to power level 7(frugal). powerLevel8(8): Feature to set to power level 8(medium). powerLevel9(9): Feature to set to power level 9(reduced). powerLevel10(10): Feature to set to power level 10(high). powerLevel11(11): Feature to set to power level 11(full). powerShutNWakeUp: Feature to shutdown and wake up a Cisco EnergyWise entity. powerUsage: Feature to manage Cisco EnergyWise usage of a Cisco EnergyWise entity. powerImportance: Feature to manage Cisco EnergyWise importance of a Cisco EnergyWise entity.")


class _CewEntNeighborIndex_Type(Unsigned32):
    """Custom type cewEntNeighborIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CewEntNeighborIndex_Type.__name__ = "Unsigned32"
_CewEntNeighborIndex_Object = MibTableColumn
cewEntNeighborIndex = _CewEntNeighborIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 2),
    _CewEntNeighborIndex_Type()
)
cewEntNeighborIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntNeighborIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewEntNeighborIndex.setDescription("This object indicates an arbitrary unsigned integer-value that uniquely identifies the Cisco EnergyWise neighbor, for which the current Cisco EnergyWise entity serves as a nanny.")
_CewEntKeyword_Type = EnergywiseKeywordList
_CewEntKeyword_Object = MibTableColumn
cewEntKeyword = _CewEntKeyword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 3),
    _CewEntKeyword_Type()
)
cewEntKeyword.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntKeyword.setStatus("current")
if mibBuilder.loadTexts:
    cewEntKeyword.setDescription("This object specifies the EnergywiseKeywordList with which this entity is tagged. This object specifies the null string if no keyword has been configured. If write access is implemented for an instance of cewEntKeyword, and a value is written into the instance, the agent must retain the supplied value in the cewEntKeyword instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewEntName_Type = SnmpAdminString
_CewEntName_Object = MibTableColumn
cewEntName = _CewEntName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 4),
    _CewEntName_Type()
)
cewEntName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntName.setStatus("current")
if mibBuilder.loadTexts:
    cewEntName.setDescription("This object specifies an administratively assigned human readable name to the Cisco EnergyWise entity. For example, we can have a switch deployed to lobby with cewEntName as 'LL'. This object specifies a null string if no name is configured. If write access is implemented for an instance of cewEntName, and a value is written into the instance, the agent must retain the supplied value in the cewEntname instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewEntRoleDescription_Type = SnmpAdminString
_CewEntRoleDescription_Object = MibTableColumn
cewEntRoleDescription = _CewEntRoleDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 5),
    _CewEntRoleDescription_Type()
)
cewEntRoleDescription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntRoleDescription.setStatus("current")
if mibBuilder.loadTexts:
    cewEntRoleDescription.setDescription("This object specifies an administratively assigned name to indicate the purpose a Cisco EnergyWise entity serves in the network. For example, we can have switches deployed to a lobby with cewEntName as 'LL', cewEntRoleDescription as 'LobbySwitch'. This object specifies a null string if no role description is configured. If write access is implemented for an instance of cewEntRoleDescription, and a value is written into the instance, the agent must retain the supplied value in the cewEntRoleDescription instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re- initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewEntFullName_Type = SnmpAdminString
_CewEntFullName_Object = MibTableColumn
cewEntFullName = _CewEntFullName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 6),
    _CewEntFullName_Type()
)
cewEntFullName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntFullName.setStatus("current")
if mibBuilder.loadTexts:
    cewEntFullName.setDescription("This object specifies the full name of a Cisco EnergyWise entity. This name is the combination of the cewDomainName, cewEntRoleDescription, cewEntName. For example, we can have a switch deployed to lobby with cewEntFullName as 'com.cisco.bldg19.LobbySwitch.LL' where, cewDomainName - gcom.cisco.bldg19 cewEntRole - LobbySwitch cewEntName - LL")
_CewEntEnergyUnits_Type = EnergywisePowerUnits
_CewEntEnergyUnits_Object = MibTableColumn
cewEntEnergyUnits = _CewEntEnergyUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 7),
    _CewEntEnergyUnits_Type()
)
cewEntEnergyUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUnits.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUnits.setDescription("This object indicates the units of power for the Cisco EnergyWise entity. The value of this column applies to the following objects: cewEntEnergyUsage cewEntEnergyUsageProvisioned.")


class _CewEntEnergyUsage_Type(Unsigned32):
    """Custom type cewEntEnergyUsage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewEntEnergyUsage_Type.__name__ = "Unsigned32"
_CewEntEnergyUsage_Object = MibTableColumn
cewEntEnergyUsage = _CewEntEnergyUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 8),
    _CewEntEnergyUsage_Type()
)
cewEntEnergyUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUsage.setDescription("This object indicates the current usage for the Cisco EnergyWise entity. This should be less than or equal to the power that can be consumed at that specified level.")


class _CewEntEnergyUsageCaliber_Type(Integer32):
    """Custom type cewEntEnergyUsageCaliber based on Integer32"""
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
        *(("max", 1),
          ("presumed", 2),
          ("unknown", 3),
          ("actual", 4),
          ("trusted", 5))
    )


_CewEntEnergyUsageCaliber_Type.__name__ = "Integer32"
_CewEntEnergyUsageCaliber_Object = MibTableColumn
cewEntEnergyUsageCaliber = _CewEntEnergyUsageCaliber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 9),
    _CewEntEnergyUsageCaliber_Type()
)
cewEntEnergyUsageCaliber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUsageCaliber.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUsageCaliber.setDescription("This object specifies the type of the usage data reported by cewEntityEnergyUsage. max: This indicates that the actual power drawn cannot be determined. A presumed value that is the maximum the Cisco EnergyWise entity could draw is provided. presumed: This indicates that the actual power drawn cannot be determined but can be presumed from the model. A dell box X draws 200W, Dell Model y draws 210W. actual: This indicates that the usage data reported is not presumed or max but the real power drawn. A PoE phone drawing X amount of power can be determined by reading from the port. A PoE phone can report the actual usage as X W. unknown: This indicates that the usage reported is unknown. In some cases, entities report aggregate power like what a lighting controller or aggregate controller does. In such cases it is not known whether the usage reported is actual or presumed. trusted: This indicates that the usage data reported was reported from another source.")
_CewEntEnergyLevel_Type = EnergywiseLevel
_CewEntEnergyLevel_Object = MibTableColumn
cewEntEnergyLevel = _CewEntEnergyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 10),
    _CewEntEnergyLevel_Type()
)
cewEntEnergyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyLevel.setDescription("This object specifies the current power level for the Cisco EnergyWise entity.")


class _CewEntEnergyUsageProvisioned_Type(Unsigned32):
    """Custom type cewEntEnergyUsageProvisioned based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewEntEnergyUsageProvisioned_Type.__name__ = "Unsigned32"
_CewEntEnergyUsageProvisioned_Object = MibTableColumn
cewEntEnergyUsageProvisioned = _CewEntEnergyUsageProvisioned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 11),
    _CewEntEnergyUsageProvisioned_Type()
)
cewEntEnergyUsageProvisioned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUsageProvisioned.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUsageProvisioned.setDescription("This object indicates the maximum power a Cisco EnergyWise entity can draw at current level.")


class _CewEntImportanceInt_Type(Unsigned32):
    """Custom type cewEntImportanceInt based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CewEntImportanceInt_Type.__name__ = "Unsigned32"
_CewEntImportanceInt_Object = MibTableColumn
cewEntImportanceInt = _CewEntImportanceInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 12),
    _CewEntImportanceInt_Type()
)
cewEntImportanceInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntImportanceInt.setStatus("current")
if mibBuilder.loadTexts:
    cewEntImportanceInt.setDescription("This object specifies Cisco EnergyWise importance for the Cisco EnergyWise entity.")


class _CewEntImportanceExt_Type(Unsigned32):
    """Custom type cewEntImportanceExt based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CewEntImportanceExt_Type.__name__ = "Unsigned32"
_CewEntImportanceExt_Object = MibTableColumn
cewEntImportanceExt = _CewEntImportanceExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 13),
    _CewEntImportanceExt_Type()
)
cewEntImportanceExt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntImportanceExt.setStatus("current")
if mibBuilder.loadTexts:
    cewEntImportanceExt.setDescription("This object indicates the sum of its own importance and intrinsic importance of all the entities dependent on it.")


class _CewEntImportanceRelative_Type(Unsigned32):
    """Custom type cewEntImportanceRelative based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CewEntImportanceRelative_Type.__name__ = "Unsigned32"
_CewEntImportanceRelative_Object = MibTableColumn
cewEntImportanceRelative = _CewEntImportanceRelative_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 14),
    _CewEntImportanceRelative_Type()
)
cewEntImportanceRelative.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntImportanceRelative.setStatus("current")
if mibBuilder.loadTexts:
    cewEntImportanceRelative.setDescription("This object indicates the relative importance of a Cisco EnergyWise entity with respect to the maximum importance value in the domain. It is derived using the formula: (cewEntImportanceExt / cewEntMaxImportance) * 100.")
_CewEntImportanceParentId_Type = EnergywiseId
_CewEntImportanceParentId_Object = MibTableColumn
cewEntImportanceParentId = _CewEntImportanceParentId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 15),
    _CewEntImportanceParentId_Type()
)
cewEntImportanceParentId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntImportanceParentId.setStatus("current")
if mibBuilder.loadTexts:
    cewEntImportanceParentId.setDescription("This object indicates a Cisco EnergyWise entity, which identifies itself as important for the current entity's functionality in the network. For example, assume a network consisting of switches, IP phones and a call manager (device which supports call related operations in a phone). Though an IP phone derives its power from the switch, it will not work if the call-manager is not operational. It clearly demonstrates the importance of the call-manager in the network. Hence it is the parent of the IP phones in terms of importance. Given a parent and child relationship this can be read as, child (IP phone) needs parent (call manager). Importance calculations enable the management stations to identify the Cisco EnergyWise entities that support other Cisco EnergyWise entities and weigh them as more important to the network as a whole.")
_CewEntParentId_Type = EnergywiseId
_CewEntParentId_Object = MibTableColumn
cewEntParentId = _CewEntParentId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 16),
    _CewEntParentId_Type()
)
cewEntParentId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntParentId.setStatus("current")
if mibBuilder.loadTexts:
    cewEntParentId.setDescription("This object indicates the Cisco EnergyWise parent of this entity. If a Cisco EnergyWise entity is a Cisco EnergyWise parent, then the value of this column is the null string.")


class _CewEntAdminStatus_Type(Integer32):
    """Custom type cewEntAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CewEntAdminStatus_Type.__name__ = "Integer32"
_CewEntAdminStatus_Object = MibTableColumn
cewEntAdminStatus = _CewEntAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 17),
    _CewEntAdminStatus_Type()
)
cewEntAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewEntAdminStatus.setDescription("A control object to indicate the administratively desired state for the Cisco EnergyWise entity. up: enables Cisco EnergyWise protocol on the entity. down: disables Cisco EnergyWise protocol on the entity.")


class _CewEntOperStatus_Type(Integer32):
    """Custom type cewEntOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("error", 3))
    )


_CewEntOperStatus_Type.__name__ = "Integer32"
_CewEntOperStatus_Object = MibTableColumn
cewEntOperStatus = _CewEntOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 18),
    _CewEntOperStatus_Type()
)
cewEntOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewEntOperStatus.setDescription("This object indicates the operational status for the Cisco EnergyWise entity. If the cewEntAdminStatus is down(2), then cewEntOperStatus should be down(2). If cewEntAdminStatus is changed to up(1), then cewEntOperStatus should change to up(1), unless some error has occurred, then it should be in error(3) state.")
_CewEntConfiguredLevel_Type = EnergywiseLevel
_CewEntConfiguredLevel_Object = MibTableColumn
cewEntConfiguredLevel = _CewEntConfiguredLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 19),
    _CewEntConfiguredLevel_Type()
)
cewEntConfiguredLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntConfiguredLevel.setStatus("current")
if mibBuilder.loadTexts:
    cewEntConfiguredLevel.setDescription("This object specifies the level set by the network administrator. The value of this object could change if the recurrence event is fired. When a network administrator sets the level of this object the value of cewEntEnergyLevel will change to that value if the configured level is successfully accepted by the system.")


class _CewEntEnergyUsageCategory_Type(Integer32):
    """Custom type cewEntEnergyUsageCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("consumer", 1),
          ("producer", 2),
          ("meter", 3))
    )


_CewEntEnergyUsageCategory_Type.__name__ = "Integer32"
_CewEntEnergyUsageCategory_Object = MibTableColumn
cewEntEnergyUsageCategory = _CewEntEnergyUsageCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 20),
    _CewEntEnergyUsageCategory_Type()
)
cewEntEnergyUsageCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUsageCategory.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUsageCategory.setDescription("This object specifies the energy usage type of this Cisco Energywise Entity. consumer: This indicates that the Cisco Energywise Entity consumes energy. producer: This indicates that the Cisco Energywise Entity generates energy. meter: This indicates that the Cisco Energywise Entity is a meter which reads the energy consumed or produced.")


class _CewEntEnergyUsageDirection_Type(Integer32):
    """Custom type cewEntEnergyUsageDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              1)
        )
    )
    namedValues = NamedValues(
        *(("out", -1),
          ("in", 1))
    )


_CewEntEnergyUsageDirection_Type.__name__ = "Integer32"
_CewEntEnergyUsageDirection_Object = MibTableColumn
cewEntEnergyUsageDirection = _CewEntEnergyUsageDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 21),
    _CewEntEnergyUsageDirection_Type()
)
cewEntEnergyUsageDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewEntEnergyUsageDirection.setStatus("current")
if mibBuilder.loadTexts:
    cewEntEnergyUsageDirection.setDescription("This object specifies the direction of the energy usage by this Cisco EnergyWise Entity, with respect to the power grid. out: This indicates that the power is being consumed or drawn out of the power grid by the Cisco EnergyWise Entity. in: This indicates that the power is being produced and supplied into the power grid by the Cisco EnergyWise Entity.")
_CewEntAllowSet_Type = TruthValue
_CewEntAllowSet_Object = MibTableColumn
cewEntAllowSet = _CewEntAllowSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 22),
    _CewEntAllowSet_Type()
)
cewEntAllowSet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntAllowSet.setStatus("current")
if mibBuilder.loadTexts:
    cewEntAllowSet.setDescription("This object specifies the value of the flag used to determine if the Cisco Energywise Query Set is set to true/false. If the flag is set to true, the cli, energywise allow query set is activated for this Cisco Energywise Entity. When its set to false, the user will be prevented from setting the parameters from the query. For more information on Cisco Energywise Queries, refer to the description above.")
_CewEntActivityCheck_Type = TruthValue
_CewEntActivityCheck_Object = MibTableColumn
cewEntActivityCheck = _CewEntActivityCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 6, 1, 23),
    _CewEntActivityCheck_Type()
)
cewEntActivityCheck.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEntActivityCheck.setStatus("current")
if mibBuilder.loadTexts:
    cewEntActivityCheck.setDescription("This object specifies the value of the flag used to determine if activity check is allowed or not on this Cisco Energywise Entity. If the flag is set to true, Energywise allows activity check to be done on this Cisco Energywise Entity.Activity check is done to determine if an IP Phone entity connected to the switch is in use or not before the port can be turned OFF or ON.")
_CewLevelTable_Object = MibTable
cewLevelTable = _CewLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7)
)
if mibBuilder.loadTexts:
    cewLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelTable.setDescription("This table lists the power usage at each level for each Cisco EnergyWise entity. This table has an expansion dependent relationship on the cewEntTable, containing rows describing each level for the corresponding Cisco EnergyWise entity.")
_CewLevelEntry_Object = MibTableRow
cewLevelEntry = _CewLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7, 1)
)
cewLevelEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENERGYWISE-MIB", "cewLevelIndex"),
)
if mibBuilder.loadTexts:
    cewLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelEntry.setDescription("A cewLevelEntry extends a corresponding cewEntEntry. This entry displays max usage and delta values at each level. For example, Given the values of a Cisco EnergyWise entity as below: Level Usage UsageProvisioned 2 11 15 UsageVector DeltaVector (0,10,15,25,35,...100) (11, 1, -4, -14, -24,...,-89)")
_CewLevelIndex_Type = EnergywiseLevel
_CewLevelIndex_Object = MibTableColumn
cewLevelIndex = _CewLevelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7, 1, 1),
    _CewLevelIndex_Type()
)
cewLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelIndex.setDescription("This object indicates the level for which this entry describes the power usage.")


class _CewLevelMaxUsage_Type(Unsigned32):
    """Custom type cewLevelMaxUsage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewLevelMaxUsage_Type.__name__ = "Unsigned32"
_CewLevelMaxUsage_Object = MibTableColumn
cewLevelMaxUsage = _CewLevelMaxUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7, 1, 2),
    _CewLevelMaxUsage_Type()
)
cewLevelMaxUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewLevelMaxUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelMaxUsage.setDescription("This object indicates the maximum power usage for the Cisco EnergyWise entity at the particular level.")


class _CewLevelDeltaUsage_Type(Integer32):
    """Custom type cewLevelDeltaUsage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CewLevelDeltaUsage_Type.__name__ = "Integer32"
_CewLevelDeltaUsage_Object = MibTableColumn
cewLevelDeltaUsage = _CewLevelDeltaUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7, 1, 3),
    _CewLevelDeltaUsage_Type()
)
cewLevelDeltaUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewLevelDeltaUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelDeltaUsage.setDescription("This object indicates the delta; that is the difference between the current cewEntityEnergyUsage and the cewLevelMaxUsage value of a Cisco EnergyWise entity at a level.")
_CewLevelUnits_Type = EnergywisePowerUnits
_CewLevelUnits_Object = MibTableColumn
cewLevelUnits = _CewLevelUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 7, 1, 4),
    _CewLevelUnits_Type()
)
cewLevelUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewLevelUnits.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelUnits.setDescription("This object indicates the Cisco EnergyWise power units for cewLevelMaxUsage and cewLevelDeltaUsage values.")
_CewProxyTable_Object = MibTable
cewProxyTable = _CewProxyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8)
)
if mibBuilder.loadTexts:
    cewProxyTable.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyTable.setDescription("This table lists Cisco EnergyWise proxies. This table has an expansion dependent relationship on the cewEntTable, containing zero or more rows for each row in the cewEntTable.")
_CewProxyEntry_Object = MibTableRow
cewProxyEntry = _CewProxyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1)
)
cewProxyEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENERGYWISE-MIB", "cewProxyId"),
)
if mibBuilder.loadTexts:
    cewProxyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyEntry.setDescription("An entry describes the attributes, required to be configured on a Cisco EnergyWise entity to reach the Cisco EnergyWise proxy. An entry is created/deleted in cewProxyTable, whenever an Cisco EnergyWise entity is configured/unconfigured with above attributes.")


class _CewProxyId_Type(Unsigned32):
    """Custom type cewProxyId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CewProxyId_Type.__name__ = "Unsigned32"
_CewProxyId_Object = MibTableColumn
cewProxyId = _CewProxyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 1),
    _CewProxyId_Type()
)
cewProxyId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewProxyId.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyId.setDescription("This object indicates an arbitrary unsigned integer-value that uniquely identifies the proxy.")
_CewProxyAddressType_Type = InetAddressType
_CewProxyAddressType_Object = MibTableColumn
cewProxyAddressType = _CewProxyAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 2),
    _CewProxyAddressType_Type()
)
cewProxyAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyAddressType.setDescription("This object specifies the address type used for cewProxyAddress. Cisco EnergyWise proxy entries are only valid for the address type of ipv4(1) and ipv6(2).")
_CewProxyAddress_Type = InetAddress
_CewProxyAddress_Object = MibTableColumn
cewProxyAddress = _CewProxyAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 3),
    _CewProxyAddress_Type()
)
cewProxyAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyAddress.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyAddress.setDescription("This object specifies the IP address of the proxy.")
_CewProxyPort_Type = InetPortNumber
_CewProxyPort_Object = MibTableColumn
cewProxyPort = _CewProxyPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 4),
    _CewProxyPort_Type()
)
cewProxyPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyPort.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyPort.setDescription("This object specifies the port used by the proxy.")
_CewProxyClass_Type = SnmpAdminString
_CewProxyClass_Object = MibTableColumn
cewProxyClass = _CewProxyClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 5),
    _CewProxyClass_Type()
)
cewProxyClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyClass.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyClass.setDescription("This object specifies a string which a network administrator can use to classify Cisco EnergyWise proxies to particular proxy type. For example, all the building controllers (Cisco EnergyWise proxies which understand BACNET proprietary protocol) will be tagged with 'BACNET' string.")


class _CewProxyStorage_Type(StorageType):
    """Custom type cewProxyStorage based on StorageType"""
    defaultValue = 2


_CewProxyStorage_Type.__name__ = "StorageType"
_CewProxyStorage_Object = MibTableColumn
cewProxyStorage = _CewProxyStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 6),
    _CewProxyStorage_Type()
)
cewProxyStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyStorage.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyStorage.setDescription("This object specifies the memory realization of a Cisco EnergyWise proxy.")
_CewProxyStatus_Type = RowStatus
_CewProxyStatus_Object = MibTableColumn
cewProxyStatus = _CewProxyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 8, 1, 7),
    _CewProxyStatus_Type()
)
cewProxyStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewProxyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewProxyStatus.setDescription("This object indicates the status of this proxy. Once the entry status has been set to active(1), the entry cannot be modified. The only operation possible after this is to delete the entry.")
_CewNeighborTable_Object = MibTable
cewNeighborTable = _CewNeighborTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9)
)
if mibBuilder.loadTexts:
    cewNeighborTable.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborTable.setDescription("This table lists Cisco EnergyWise neighbors. Cisco EnergyWise entity reports its connection to the network via a discovery protocol. When a new Cisco EnergyWise neighbor is discovered, this table is updated with the new entry. When the Cisco EnergyWise neighbor looses its connection, corresponding neighbor entry is deleted from the table.")
_CewNeighborEntry_Object = MibTableRow
cewNeighborEntry = _CewNeighborEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1)
)
cewNeighborEntry.setIndexNames(
    (0, "CISCO-ENERGYWISE-MIB", "cewNeighborIndex"),
)
if mibBuilder.loadTexts:
    cewNeighborEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEntry.setDescription("An entry in the cewNeighborTable. An entry describes the attributes of the Cisco EnergyWise neighbor, either discovered through a discovery protocol or has been added as a static neighbor by the management station.")


class _CewNeighborIndex_Type(Unsigned32):
    """Custom type cewNeighborIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CewNeighborIndex_Type.__name__ = "Unsigned32"
_CewNeighborIndex_Object = MibTableColumn
cewNeighborIndex = _CewNeighborIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 1),
    _CewNeighborIndex_Type()
)
cewNeighborIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewNeighborIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborIndex.setDescription("This object indicates an arbitrary unsigned integer-value that uniquely identifies the Cisco EnergyWise neighbor.")
_CewNeighborId_Type = EnergywiseId
_CewNeighborId_Object = MibTableColumn
cewNeighborId = _CewNeighborId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 2),
    _CewNeighborId_Type()
)
cewNeighborId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborId.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborId.setDescription("This object specifies the Cisco EnergyWise identifier of the neighbor.")


class _CewNeighborType_Type(Integer32):
    """Custom type cewNeighborType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("child", 3))
    )


_CewNeighborType_Type.__name__ = "Integer32"
_CewNeighborType_Object = MibTableColumn
cewNeighborType = _CewNeighborType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 3),
    _CewNeighborType_Type()
)
cewNeighborType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborType.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborType.setDescription("This object specifies the type of a Cisco EnergyWise neighbor static : specifies a neighbor which is added statically. dynamic : specifies a neighbor added dynamically, by a discovery protocol. child : specifies a neighbor which needs a parent to nanny.")
_CewNeighborHeartBeat_Type = TimeStamp
_CewNeighborHeartBeat_Object = MibTableColumn
cewNeighborHeartBeat = _CewNeighborHeartBeat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 4),
    _CewNeighborHeartBeat_Type()
)
cewNeighborHeartBeat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborHeartBeat.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborHeartBeat.setDescription("This object indicates the value of sysUpTime the last time a heartbeat was received from the neighbor Cisco EnergyWise entity.")


class _CewNeighborStorage_Type(StorageType):
    """Custom type cewNeighborStorage based on StorageType"""
    defaultValue = 2


_CewNeighborStorage_Type.__name__ = "StorageType"
_CewNeighborStorage_Object = MibTableColumn
cewNeighborStorage = _CewNeighborStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 5),
    _CewNeighborStorage_Type()
)
cewNeighborStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborStorage.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborStorage.setDescription("This object specifies the memory realization of a Cisco EnergyWise neighbor.")
_CewNeighborStatus_Type = RowStatus
_CewNeighborStatus_Object = MibTableColumn
cewNeighborStatus = _CewNeighborStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 6),
    _CewNeighborStatus_Type()
)
cewNeighborStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborStatus.setDescription("This object indicates the status of this neighbor. Once the entry status has been set to active(1), the entry cannot be modified. The only operation possible after this is to delete the entry.")
_CewNeighborDeviceType_Type = SnmpAdminString
_CewNeighborDeviceType_Object = MibTableColumn
cewNeighborDeviceType = _CewNeighborDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 7),
    _CewNeighborDeviceType_Type()
)
cewNeighborDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborDeviceType.setDescription("This object specifies the device type of the Cisco EnergyWise neighbor. This object should be same as the cewDeviceType of the neighbor.")
_CewNeighborKeyword_Type = EnergywiseKeywordList
_CewNeighborKeyword_Object = MibTableColumn
cewNeighborKeyword = _CewNeighborKeyword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 8),
    _CewNeighborKeyword_Type()
)
cewNeighborKeyword.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborKeyword.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborKeyword.setDescription("This object specifies the EnergywiseKeywordList with which this Cisco Energywise endpoint neighbor entity is tagged. If cewNeighborConfiguredKeyword is successfully changed, the new value will be copied over to cewNeighborKeyword to make both the objects have the same value. This object specifies the null string if no keyword has been configured.")
_CewNeighborConfiguredKeyword_Type = EnergywiseKeywordList
_CewNeighborConfiguredKeyword_Object = MibTableColumn
cewNeighborConfiguredKeyword = _CewNeighborConfiguredKeyword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 9),
    _CewNeighborConfiguredKeyword_Type()
)
cewNeighborConfiguredKeyword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborConfiguredKeyword.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborConfiguredKeyword.setDescription("This object specifies the keyword configured by the network administrator on the adjacent Cisco energywise neighbor/child entity. If the neighbor is of type child and a keyword is configured, the switch will attempt to set the endpoint neighbor/child entity with this value. If the set operation is successful, cewNeighborKeyword will be set with the configured keyword. This object specifies the EnergywiseKeywordList with which current Cisco Energywise neighbor/endpoint entity is tagged. This object specifies the null string if no keyword has been configured. If write access is implemented for an instance of cewNeighborConfiguredKeyword, and a value is written into the instance,the agent must retain the supplied value in the cewNeighborConfiguredKeyword instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewNeighborName_Type = SnmpAdminString
_CewNeighborName_Object = MibTableColumn
cewNeighborName = _CewNeighborName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 10),
    _CewNeighborName_Type()
)
cewNeighborName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborName.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborName.setDescription("This object specifies an administratively assigned human readable name to the Cisco Energywise endpoint neighbor/child. If cewNeighborConfiguredName is successfully changed, the new value will be copied over to cewNeighborName to make both the objects have the same value. This object specifies a null string if no name is configured.")
_CewNeighborConfiguredName_Type = SnmpAdminString
_CewNeighborConfiguredName_Object = MibTableColumn
cewNeighborConfiguredName = _CewNeighborConfiguredName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 11),
    _CewNeighborConfiguredName_Type()
)
cewNeighborConfiguredName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborConfiguredName.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborConfiguredName.setDescription("This object specifies the name configured on the adjacent Cisco Energywise neighbor/child entity. If the neighbor is of type child and a name is configured, the switch will attempt to set the endpoint neighbor/child entity with this value. If successful,cewNeighborName will be set with the configured name. This object specifies a null string if no name is configured. If write access is implemented for an instance of cewNeighborConfiguredName, and a value is written into the instance, the agent must retain the supplied value in the cewNeighborConfiguredName instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewNeighborRoleDescription_Type = SnmpAdminString
_CewNeighborRoleDescription_Object = MibTableColumn
cewNeighborRoleDescription = _CewNeighborRoleDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 12),
    _CewNeighborRoleDescription_Type()
)
cewNeighborRoleDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborRoleDescription.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborRoleDescription.setDescription("This object specifies an administratively assigned name to indicate the purpose the Cisco Energywise endpoint neighbor/child serves in the network.If cewNeighborConfiguredRoleDesc is successfully changed, the new value will be copied over to cewNeighborRoleDescription to make both the objects have the same value. This object specifies a null string if no role description is configured.")
_CewNeighborConfiguredRoleDesc_Type = SnmpAdminString
_CewNeighborConfiguredRoleDesc_Object = MibTableColumn
cewNeighborConfiguredRoleDesc = _CewNeighborConfiguredRoleDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 13),
    _CewNeighborConfiguredRoleDesc_Type()
)
cewNeighborConfiguredRoleDesc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborConfiguredRoleDesc.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborConfiguredRoleDesc.setDescription("This object specifies the role configured on the adjacent Cisco Energywise neighbor/child entity.If the neighbor is of type child and a role is configured, the switch will attempt to set the endpoint neighbor/child entity with this value. If successful, cewNeighborRoleDesc will be set with the configured role. This object specifies an administratively assigned name to indicate the purpose a Cisco EnergyWise entity serves in the network. This object specifies a null string if no role description is configured. If write access is implemented for an instance of cewNeighborConfiguredRoleDesc, and a value is written into the instance, the agent must retain the supplied value in the cewNeighborConfiguredRoleDesc instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CewNeighborEnergyLevel_Type = EnergywiseLevel
_CewNeighborEnergyLevel_Object = MibTableColumn
cewNeighborEnergyLevel = _CewNeighborEnergyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 14),
    _CewNeighborEnergyLevel_Type()
)
cewNeighborEnergyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborEnergyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEnergyLevel.setDescription("This object specifies the current power level for the Cisco EnergyWise neighbor/child entity.")
_CewNeighborConfiguredLevel_Type = EnergywiseLevel
_CewNeighborConfiguredLevel_Object = MibTableColumn
cewNeighborConfiguredLevel = _CewNeighborConfiguredLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 15),
    _CewNeighborConfiguredLevel_Type()
)
cewNeighborConfiguredLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborConfiguredLevel.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborConfiguredLevel.setDescription("This object specifies the level configured on the adjacent Cisco Energywise neighbor/child entity. If the neighbor is of type child and a level is configured, the switch will attempt to set the endpoint neighbor/child entity with this value. If successful, cewNeighborEnergyLevel will be set with the configured level.")


class _CewNeighborImportance_Type(Unsigned32):
    """Custom type cewNeighborImportance based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CewNeighborImportance_Type.__name__ = "Unsigned32"
_CewNeighborImportance_Object = MibTableColumn
cewNeighborImportance = _CewNeighborImportance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 16),
    _CewNeighborImportance_Type()
)
cewNeighborImportance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborImportance.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborImportance.setDescription("This object specifies Cisco EnergyWise importance for the Cisco EnergyWise neighbor/child entity.")


class _CewNeighborConfiguredImportance_Type(Unsigned32):
    """Custom type cewNeighborConfiguredImportance based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CewNeighborConfiguredImportance_Type.__name__ = "Unsigned32"
_CewNeighborConfiguredImportance_Object = MibTableColumn
cewNeighborConfiguredImportance = _CewNeighborConfiguredImportance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 17),
    _CewNeighborConfiguredImportance_Type()
)
cewNeighborConfiguredImportance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewNeighborConfiguredImportance.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborConfiguredImportance.setDescription("This object specifies the importance configured on the adjacent Cisco Energywise neighbor/child entity. If the neighbor is of type child and the importance is configured, the switch will attempt to set the endpoint neighbor/child entity with this value. If successful, cewNeighborImportance will be set with the configured importance.")
_CewNeighborEnergyUnits_Type = EnergywisePowerUnits
_CewNeighborEnergyUnits_Object = MibTableColumn
cewNeighborEnergyUnits = _CewNeighborEnergyUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 18),
    _CewNeighborEnergyUnits_Type()
)
cewNeighborEnergyUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborEnergyUnits.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEnergyUnits.setDescription("This object indicates the units of power for the Cisco Energywise neighbor/child entity. The value of this column applies to the following objects: cewNeighborEnergyUsage")


class _CewNeighborEnergyUsage_Type(Unsigned32):
    """Custom type cewNeighborEnergyUsage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewNeighborEnergyUsage_Type.__name__ = "Unsigned32"
_CewNeighborEnergyUsage_Object = MibTableColumn
cewNeighborEnergyUsage = _CewNeighborEnergyUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 19),
    _CewNeighborEnergyUsage_Type()
)
cewNeighborEnergyUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsage.setDescription("This object indicates the current usage for the Cisco EnergyWise neighbor/child entity. This should be less than or equal to the power that can be consumed at that specified level.")


class _CewNeighborEnergyUsageCategory_Type(Integer32):
    """Custom type cewNeighborEnergyUsageCategory based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("consumer", 1),
          ("producer", 2),
          ("meter", 3))
    )


_CewNeighborEnergyUsageCategory_Type.__name__ = "Integer32"
_CewNeighborEnergyUsageCategory_Object = MibTableColumn
cewNeighborEnergyUsageCategory = _CewNeighborEnergyUsageCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 20),
    _CewNeighborEnergyUsageCategory_Type()
)
cewNeighborEnergyUsageCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsageCategory.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsageCategory.setDescription("This object specifies the energy usage type of the Cisco Energywise neighbor/child entity. consumer: This indicates that the neighbor consumes energy. producer: This indicates that the neighbor generates energy. meter: This indicates that the neighbor is a meter which reads the energy consumed or produced.")


class _CewNeighborEnergyUsageDirection_Type(Integer32):
    """Custom type cewNeighborEnergyUsageDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(-1,
              1)
        )
    )
    namedValues = NamedValues(
        *(("out", -1),
          ("in", 1))
    )


_CewNeighborEnergyUsageDirection_Type.__name__ = "Integer32"
_CewNeighborEnergyUsageDirection_Object = MibTableColumn
cewNeighborEnergyUsageDirection = _CewNeighborEnergyUsageDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 21),
    _CewNeighborEnergyUsageDirection_Type()
)
cewNeighborEnergyUsageDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsageDirection.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborEnergyUsageDirection.setDescription("This object specifies the direction of the energy usage with respect to the power grid for this Cisco Energywise neighbor entity. Example: A solar panel is a consumer, drawing power during some part of the day, taking in power from the grid. It can also generate power out to the grid at other times. out: This indicates that the power is being consumed or drawn out by the Cisco EnergyWise neighbor entity. in: This indicates that the power is being produced and supplied back into the power grid by the Cisco EnergyWise neighbor entity.")
_CewNeighborMacAddress_Type = MacAddress
_CewNeighborMacAddress_Object = MibTableColumn
cewNeighborMacAddress = _CewNeighborMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 22),
    _CewNeighborMacAddress_Type()
)
cewNeighborMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborMacAddress.setDescription("This object specifies the MAC Address of the Cisco EnergyWise endpoint that is connected to the Cisco EnergyWise Entity.")
_CewNeighborPhysicalEntityId_Type = EntPhysicalIndexOrZero
_CewNeighborPhysicalEntityId_Object = MibTableColumn
cewNeighborPhysicalEntityId = _CewNeighborPhysicalEntityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 23),
    _CewNeighborPhysicalEntityId_Type()
)
cewNeighborPhysicalEntityId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborPhysicalEntityId.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborPhysicalEntityId.setDescription("This object specifies the entity physical index of the Cisco Energywise Neighbor. If the neighbor is not a cisco device that supports the cisco entity MIB, this value will be zero.")
_CewNeighborParentPortIndex_Type = EntPhysicalIndexOrZero
_CewNeighborParentPortIndex_Object = MibTableColumn
cewNeighborParentPortIndex = _CewNeighborParentPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 9, 1, 24),
    _CewNeighborParentPortIndex_Type()
)
cewNeighborParentPortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborParentPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborParentPortIndex.setDescription("This object specifies the entPhysicalIndex of the interface on the switch to which the Cisco EnergyWise endpoint is connected.")
_CewEventTable_Object = MibTable
cewEventTable = _CewEventTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10)
)
if mibBuilder.loadTexts:
    cewEventTable.setStatus("current")
if mibBuilder.loadTexts:
    cewEventTable.setDescription("This table lists Cisco EnergyWise events. This table has an expansion dependent relationship on the cewEntTable, containing zero or more rows for each row in the cewEntTable.")
_CewEventEntry_Object = MibTableRow
cewEventEntry = _CewEventEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1)
)
cewEventEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENERGYWISE-MIB", "cewEventIndex"),
)
if mibBuilder.loadTexts:
    cewEventEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewEventEntry.setDescription("An entry describes the attributes, required to be configured on a Cisco EnergyWise entity, to trigger the Cisco EnergyWise event. An entry is created/deleted in cewEventTable, whenever an Cisco EnergyWise entity is configured/unconfigured with above attributes.")


class _CewEventIndex_Type(Unsigned32):
    """Custom type cewEventIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CewEventIndex_Type.__name__ = "Unsigned32"
_CewEventIndex_Object = MibTableColumn
cewEventIndex = _CewEventIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 1),
    _CewEventIndex_Type()
)
cewEventIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewEventIndex.setDescription("This object specifies an arbitrary unsigned integer-value that uniquely identifies the Cisco EnergyWise event.")
_CewEventLevel_Type = EnergywiseLevel
_CewEventLevel_Object = MibTableColumn
cewEventLevel = _CewEventLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 2),
    _CewEventLevel_Type()
)
cewEventLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventLevel.setStatus("current")
if mibBuilder.loadTexts:
    cewEventLevel.setDescription("This object specifies the level at which a Cisco EnergyWise entity is set for an event.")


class _CewEventRecurrence_Type(TruthValue):
    """Custom type cewEventRecurrence based on TruthValue"""
    defaultValue = 1


_CewEventRecurrence_Type.__name__ = "TruthValue"
_CewEventRecurrence_Object = MibTableColumn
cewEventRecurrence = _CewEventRecurrence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 3),
    _CewEventRecurrence_Type()
)
cewEventRecurrence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventRecurrence.setStatus("current")
if mibBuilder.loadTexts:
    cewEventRecurrence.setDescription("This object specifies whether an event is a recurring event. true: If this policy is a recurring event. false: If this policy is not a recurring event.")
_CewEventTime_Type = SnmpAdminString
_CewEventTime_Object = MibTableColumn
cewEventTime = _CewEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 4),
    _CewEventTime_Type()
)
cewEventTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventTime.setStatus("current")
if mibBuilder.loadTexts:
    cewEventTime.setDescription("This object specifies a string-value describing the details regarding the time at which the event should get triggered. For example, 00:30 Hrs on Jan, June & Dec, every weekday (Mon-Fri) 30 0 * 1,6,12 1-5 * * * * * command to be executed - - - - - | | | | | | | | | +----- day of week (0 - 6) Sunday=0 | | | +------- month (1 - 12) | | +--------- day of month (1 - 31) | +----------- hour (0 - 23) +------------- min (0 - 59) Other management interfaces (e.g., local console) will configure time in the above manner. cewEventTime can also have wild cards as shown in the above example.")


class _CewEventStorage_Type(StorageType):
    """Custom type cewEventStorage based on StorageType"""
    defaultValue = 2


_CewEventStorage_Type.__name__ = "StorageType"
_CewEventStorage_Object = MibTableColumn
cewEventStorage = _CewEventStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 5),
    _CewEventStorage_Type()
)
cewEventStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventStorage.setStatus("current")
if mibBuilder.loadTexts:
    cewEventStorage.setDescription("This object specifies the memory realization of a Cisco EnergyWise event.")
_CewEventStatus_Type = RowStatus
_CewEventStatus_Object = MibTableColumn
cewEventStatus = _CewEventStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 6),
    _CewEventStatus_Type()
)
cewEventStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventStatus.setStatus("current")
if mibBuilder.loadTexts:
    cewEventStatus.setDescription("This object indicates the status of this event. Once the entry status has been set to active(1), the entry cannot be modified. The only operation possible after this is to delete the entry.")


class _CewEventImportance_Type(Unsigned32):
    """Custom type cewEventImportance based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CewEventImportance_Type.__name__ = "Unsigned32"
_CewEventImportance_Object = MibTableColumn
cewEventImportance = _CewEventImportance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 10, 1, 7),
    _CewEventImportance_Type()
)
cewEventImportance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cewEventImportance.setStatus("current")
if mibBuilder.loadTexts:
    cewEventImportance.setDescription("This object specifies the importance at which a Cisco EnergyWise entity is set for an event.")
_CewLevelChangeNotifEnable_Type = TruthValue
_CewLevelChangeNotifEnable_Object = MibScalar
cewLevelChangeNotifEnable = _CewLevelChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 11),
    _CewLevelChangeNotifEnable_Type()
)
cewLevelChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewLevelChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cewLevelChangeNotifEnable.setDescription("This object specifies whether to enable/disable the cewLevelChange notification.")
_CewNeighborAddedNotifEnable_Type = TruthValue
_CewNeighborAddedNotifEnable_Object = MibScalar
cewNeighborAddedNotifEnable = _CewNeighborAddedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 12),
    _CewNeighborAddedNotifEnable_Type()
)
cewNeighborAddedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewNeighborAddedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborAddedNotifEnable.setDescription("This object specifies whether to enable/disable the cewNeighborAdded notification.")
_CewNeighborDeletedNotifEnable_Type = TruthValue
_CewNeighborDeletedNotifEnable_Object = MibScalar
cewNeighborDeletedNotifEnable = _CewNeighborDeletedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 13),
    _CewNeighborDeletedNotifEnable_Type()
)
cewNeighborDeletedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewNeighborDeletedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborDeletedNotifEnable.setDescription("This object specifies whether to enable/disable the cewNeighborDeleted notification.")
_CewEventOccuredNotifEnable_Type = TruthValue
_CewEventOccuredNotifEnable_Object = MibScalar
cewEventOccuredNotifEnable = _CewEventOccuredNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 14),
    _CewEventOccuredNotifEnable_Type()
)
cewEventOccuredNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEventOccuredNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cewEventOccuredNotifEnable.setDescription("This object specifies whether to enable/disable the cewEventOccured notification.")


class _CewEventOccuredErrorCode_Type(Integer32):
    """Custom type cewEventOccuredErrorCode based on Integer32"""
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
        *(("noerror", 1),
          ("wrongtype", 2),
          ("outofrange", 3),
          ("swfault", 4),
          ("hwfault", 5))
    )


_CewEventOccuredErrorCode_Type.__name__ = "Integer32"
_CewEventOccuredErrorCode_Object = MibScalar
cewEventOccuredErrorCode = _CewEventOccuredErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 15),
    _CewEventOccuredErrorCode_Type()
)
cewEventOccuredErrorCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cewEventOccuredErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cewEventOccuredErrorCode.setDescription("An enumerated integer value that represents different error codes when an event occurs. noerror(1) : Event occurred without any error. wrongtype(2) : Event was set with wrong value. outofrange(3) : Set on event called with out of range values. swfault(4) : Event encountered a software fault. hwfault(5) : Event encountered a hardware fault.")
_CewManagementSecret_Type = SnmpAdminString
_CewManagementSecret_Object = MibScalar
cewManagementSecret = _CewManagementSecret_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 16),
    _CewManagementSecret_Type()
)
cewManagementSecret.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewManagementSecret.setStatus("current")
if mibBuilder.loadTexts:
    cewManagementSecret.setDescription("This object specifies the shared secret used to allow Management station to authenticate itself to connect to current Cisco EnergyWise entity via the management port over different type of protocols like HTTP, SSH. This object should be set by the user or network administrator with very high access control using only SNMPv3 protocol with authentication and privilege options.")
_CewEndPointSecret_Type = SnmpAdminString
_CewEndPointSecret_Object = MibScalar
cewEndPointSecret = _CewEndPointSecret_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 17),
    _CewEndPointSecret_Type()
)
cewEndPointSecret.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEndPointSecret.setStatus("current")
if mibBuilder.loadTexts:
    cewEndPointSecret.setDescription("This object specifies the shared secret used to allow endpoints to authenticate messages that are send between current Cisco EnergyWise entity and discovered endpoints. An endpoint is a device having the capability to receive and respond Cisco EnergyWise communication messages. For example, A Desktop PC or a Laptop connected to port of a switch is an endpoint. This object should be set by the user or network administrator with very high access control using only SNMPv3 protocol with authentication and privilege options.")
_CewDomainSecret_Type = SnmpAdminString
_CewDomainSecret_Object = MibScalar
cewDomainSecret = _CewDomainSecret_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 18),
    _CewDomainSecret_Type()
)
cewDomainSecret.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewDomainSecret.setStatus("current")
if mibBuilder.loadTexts:
    cewDomainSecret.setDescription("This object specifies the shared secret used by all the Cisco EnergyWise entities to determine their membership with a domain specified by cewDomainName. All the communications between the Cisco EnergyWise entities will be authorized based this object to keep the communication secure. This object should be set by the user or network administrator with very high access control using only SNMPv3 protocol with authentication and privilege options.")


class _CewProtocol_Type(Integer32):
    """Custom type cewProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("udp", 1)
    )


_CewProtocol_Type.__name__ = "Integer32"
_CewProtocol_Object = MibScalar
cewProtocol = _CewProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 19),
    _CewProtocol_Type()
)
cewProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cewProtocol.setDescription("This object specifies the protocol used for communication between Cisco EnergyWise entities.")
_CewAddressType_Type = InetAddressType
_CewAddressType_Object = MibScalar
cewAddressType = _CewAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 20),
    _CewAddressType_Type()
)
cewAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cewAddressType.setDescription("This object specifies the address type used for cewAddress. Cisco EnergyWise is only valid for the address type of ipv4(1) and ipv6(2).")
_CewAddress_Type = InetAddress
_CewAddress_Object = MibScalar
cewAddress = _CewAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 21),
    _CewAddress_Type()
)
cewAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewAddress.setStatus("current")
if mibBuilder.loadTexts:
    cewAddress.setDescription("This object specifies the IP address of the interface that sends EnergyWise communication messages.")
_CewPort_Type = InetPortNumber
_CewPort_Object = MibScalar
cewPort = _CewPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 22),
    _CewPort_Type()
)
cewPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewPort.setStatus("current")
if mibBuilder.loadTexts:
    cewPort.setDescription("This object specifies the port number used for sending and receiving the Cisco EnergyWise communication messages.")


class _CewEnable_Type(Integer32):
    """Custom type cewEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CewEnable_Type.__name__ = "Integer32"
_CewEnable_Object = MibScalar
cewEnable = _CewEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 23),
    _CewEnable_Type()
)
cewEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewEnable.setStatus("current")
if mibBuilder.loadTexts:
    cewEnable.setDescription("A control object to activate/de-activate Cisco EnergyWise protocol at global level on a Cisco EnergyWise entity (e.g. Switch). This object should be set to enable state only when the following objects are set: cewDomainName cewDomainSecret cewProtocol cewPort cewAddressType cewAddress enable: enables Cisco EnergyWise protocol at a global level on a Cisco EnergyWise entity. disable: disables Cisco EnergyWise protocol at a global level on a Cisco EnergyWise entity.")
_CewVersion_Type = SnmpAdminString
_CewVersion_Object = MibScalar
cewVersion = _CewVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 24),
    _CewVersion_Type()
)
cewVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewVersion.setStatus("current")
if mibBuilder.loadTexts:
    cewVersion.setDescription("This object specifies the current version of the Cisco EnergyWise software running on a Cisco Energywise Entity.")


class _CewDeviceTotalUsage_Type(Unsigned32):
    """Custom type cewDeviceTotalUsage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewDeviceTotalUsage_Type.__name__ = "Unsigned32"
_CewDeviceTotalUsage_Object = MibScalar
cewDeviceTotalUsage = _CewDeviceTotalUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 25),
    _CewDeviceTotalUsage_Type()
)
cewDeviceTotalUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewDeviceTotalUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewDeviceTotalUsage.setUnits("watts")
if mibBuilder.loadTexts:
    cewDeviceTotalUsage.setDescription("This object indicates the sum of the cewEntEnergyUsage of the current Cisco EnergyWise entity and the cewEntEnergyUsage of all its children.")
_CewDeviceTotalUsageUnits_Type = EnergywisePowerUnits
_CewDeviceTotalUsageUnits_Object = MibScalar
cewDeviceTotalUsageUnits = _CewDeviceTotalUsageUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 26),
    _CewDeviceTotalUsageUnits_Type()
)
cewDeviceTotalUsageUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewDeviceTotalUsageUnits.setStatus("current")
if mibBuilder.loadTexts:
    cewDeviceTotalUsageUnits.setUnits("watts")
if mibBuilder.loadTexts:
    cewDeviceTotalUsageUnits.setDescription("This object indicates the units of power for cewDeviceTotalUsage.")
_CewDeviceType_Type = SnmpAdminString
_CewDeviceType_Object = MibScalar
cewDeviceType = _CewDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 27),
    _CewDeviceType_Type()
)
cewDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cewDeviceType.setDescription("This object specifies the type of the Cisco EnergyWise device.")
_CewAllowSet_Type = TruthValue
_CewAllowSet_Object = MibScalar
cewAllowSet = _CewAllowSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 28),
    _CewAllowSet_Type()
)
cewAllowSet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cewAllowSet.setStatus("current")
if mibBuilder.loadTexts:
    cewAllowSet.setDescription("When this object is set to true, the cli, energywise allow query set is activated for the Cisco Energywise Entity. When its set to false, the user will be prevented from setting the parameters from the query.")
_CewNeighborLevelTable_Object = MibTable
cewNeighborLevelTable = _CewNeighborLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29)
)
if mibBuilder.loadTexts:
    cewNeighborLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelTable.setDescription("This table lists the power usage at each level for each Cisco EnergyWise neighbor entity. This table has an expansion dependent relationship on the cewNeighborTable, containing rows describing each level for the corresponding Cisco EnergyWise neighbor entity.")
_CewNeighborLevelEntry_Object = MibTableRow
cewNeighborLevelEntry = _CewNeighborLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29, 1)
)
cewNeighborLevelEntry.setIndexNames(
    (0, "CISCO-ENERGYWISE-MIB", "cewNeighborIndex"),
    (0, "CISCO-ENERGYWISE-MIB", "cewNeighborLevelIndex"),
)
if mibBuilder.loadTexts:
    cewNeighborLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelEntry.setDescription("A cewNeighborLevelEntry extends a corresponding cewNeighborEntry. This entry displays max usage and delta values at each level. For example, Given the values of a Cisco EnergyWise Neighbor entity as below: Level Usage UsageProvisioned 2 11 15 UsageVector DeltaVector (0,10,15,25,35,...100) (11, 1, -4, -14, -24,...,-89)")
_CewNeighborLevelIndex_Type = EnergywiseLevel
_CewNeighborLevelIndex_Object = MibTableColumn
cewNeighborLevelIndex = _CewNeighborLevelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29, 1, 1),
    _CewNeighborLevelIndex_Type()
)
cewNeighborLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cewNeighborLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelIndex.setDescription("This object indicates the level for which this neighbor describes the power usage.")


class _CewNeighborLevelMaxUsage_Type(Unsigned32):
    """Custom type cewNeighborLevelMaxUsage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CewNeighborLevelMaxUsage_Type.__name__ = "Unsigned32"
_CewNeighborLevelMaxUsage_Object = MibTableColumn
cewNeighborLevelMaxUsage = _CewNeighborLevelMaxUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29, 1, 2),
    _CewNeighborLevelMaxUsage_Type()
)
cewNeighborLevelMaxUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborLevelMaxUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelMaxUsage.setDescription("This object indicates the maximum power usage for the Cisco EnergyWise neighbor at the particular level.")


class _CewNeighborLevelDeltaUsage_Type(Integer32):
    """Custom type cewNeighborLevelDeltaUsage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CewNeighborLevelDeltaUsage_Type.__name__ = "Integer32"
_CewNeighborLevelDeltaUsage_Object = MibTableColumn
cewNeighborLevelDeltaUsage = _CewNeighborLevelDeltaUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29, 1, 3),
    _CewNeighborLevelDeltaUsage_Type()
)
cewNeighborLevelDeltaUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborLevelDeltaUsage.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelDeltaUsage.setDescription("This object indicates the delta; that is the difference between the current cewNeighborEnergyUsage and the cewNeighborLevelMaxUsage value of the Cisco EnergyWise neighbor at a level.")
_CewNeighborLevelUnits_Type = EnergywisePowerUnits
_CewNeighborLevelUnits_Object = MibTableColumn
cewNeighborLevelUnits = _CewNeighborLevelUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 1, 29, 1, 4),
    _CewNeighborLevelUnits_Type()
)
cewNeighborLevelUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cewNeighborLevelUnits.setStatus("current")
if mibBuilder.loadTexts:
    cewNeighborLevelUnits.setDescription("This object indicates the Cisco EnergyWise power units for cewNeighborLevelMaxUsage cewNeighborLevelDeltaUsage")
_CiscoEnergywiseMIBConform_ObjectIdentity = ObjectIdentity
ciscoEnergywiseMIBConform = _CiscoEnergywiseMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2)
)
_CiscoEnergywiseMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEnergywiseMIBCompliances = _CiscoEnergywiseMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1)
)
_CiscoEnergywiseMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEnergywiseMIBGroups = _CiscoEnergywiseMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2)
)

# Managed Objects groups

ciscoEnergywiseEntityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 1)
)
ciscoEnergywiseEntityGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewMaxImportance"),
        ("CISCO-ENERGYWISE-MIB", "cewMaxImportanceId"),
        ("CISCO-ENERGYWISE-MIB", "cewEntNeighborIndex"),
        ("CISCO-ENERGYWISE-MIB", "cewEntNannyVector"),
        ("CISCO-ENERGYWISE-MIB", "cewEntKeyword"),
        ("CISCO-ENERGYWISE-MIB", "cewEntName"),
        ("CISCO-ENERGYWISE-MIB", "cewEntRoleDescription"),
        ("CISCO-ENERGYWISE-MIB", "cewEntFullName"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyUnits"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyUsageProvisioned"),
        ("CISCO-ENERGYWISE-MIB", "cewEntImportanceInt"),
        ("CISCO-ENERGYWISE-MIB", "cewEntImportanceExt"),
        ("CISCO-ENERGYWISE-MIB", "cewEntImportanceParentId"),
        ("CISCO-ENERGYWISE-MIB", "cewEntParentId"),
        ("CISCO-ENERGYWISE-MIB", "cewEntImportanceRelative"),
        ("CISCO-ENERGYWISE-MIB", "cewEntAdminStatus"),
        ("CISCO-ENERGYWISE-MIB", "cewEntOperStatus"),
        ("CISCO-ENERGYWISE-MIB", "cewLevelMaxUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewLevelDeltaUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewLevelUnits"),
        ("CISCO-ENERGYWISE-MIB", "cewDeviceId"),
        ("CISCO-ENERGYWISE-MIB", "cewDeviceNeighborCount"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyUsageCaliber"),
        ("CISCO-ENERGYWISE-MIB", "cewDomainName"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroup.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise entity.")

ciscoEnergywiseNeighborGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 2)
)
ciscoEnergywiseNeighborGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewNeighborId"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborType"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborHeartBeat"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborStatus"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborStorage"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroup.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise neighbor.")

ciscoEnergywiseEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 3)
)
ciscoEnergywiseEventGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewEventLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewEventRecurrence"),
        ("CISCO-ENERGYWISE-MIB", "cewEventStatus"),
        ("CISCO-ENERGYWISE-MIB", "cewEventTime"),
        ("CISCO-ENERGYWISE-MIB", "cewEventStorage"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccuredErrorCode"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEventGroup.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise event.")

ciscoEnergywiseProxyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 4)
)
ciscoEnergywiseProxyGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewProxyAddressType"),
        ("CISCO-ENERGYWISE-MIB", "cewProxyAddress"),
        ("CISCO-ENERGYWISE-MIB", "cewProxyPort"),
        ("CISCO-ENERGYWISE-MIB", "cewProxyClass"),
        ("CISCO-ENERGYWISE-MIB", "cewProxyStorage"),
        ("CISCO-ENERGYWISE-MIB", "cewProxyStatus"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseProxyGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseProxyGroup.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise proxy.")

ciscoEnergywiseNotifEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 6)
)
ciscoEnergywiseNotifEnableGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewLevelChangeNotifEnable"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborAddedNotifEnable"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborDeletedNotifEnable"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccuredNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNotifEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseNotifEnableGroup.setDescription("This group contains the collection of all the notification enable objects for a Cisco EnergyWise Entity.")

ciscoEnergywiseActivationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 7)
)
ciscoEnergywiseActivationGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewDomainName"),
        ("CISCO-ENERGYWISE-MIB", "cewDomainSecret"),
        ("CISCO-ENERGYWISE-MIB", "cewProtocol"),
        ("CISCO-ENERGYWISE-MIB", "cewAddressType"),
        ("CISCO-ENERGYWISE-MIB", "cewAddress"),
        ("CISCO-ENERGYWISE-MIB", "cewPort"),
        ("CISCO-ENERGYWISE-MIB", "cewEnable"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseActivationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseActivationGroup.setDescription("This group contains the collection of all the objects required to activate Cisco EnergyWise on Cisco EnergyWise entity.")

ciscoEnergywiseEntityGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 8)
)
ciscoEnergywiseEntityGroupSup1.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewEntConfiguredLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewVersion"),
        ("CISCO-ENERGYWISE-MIB", "cewManagementSecret"),
        ("CISCO-ENERGYWISE-MIB", "cewEndPointSecret"),
        ("CISCO-ENERGYWISE-MIB", "cewDeviceTotalUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewDeviceTotalUsageUnits"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup1.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise entity.")

ciscoEnergywiseEventGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 9)
)
ciscoEnergywiseEventGroupSup1.setObjects(
    ("CISCO-ENERGYWISE-MIB", "cewEventImportance")
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEventGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEventGroupSup1.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise event.")

ciscoEnergywiseEntityGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 11)
)
ciscoEnergywiseEntityGroupSup2.setObjects(
    ("CISCO-ENERGYWISE-MIB", "cewDeviceType")
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup2.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise event.")

ciscoEnergywiseNeighborGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 12)
)
ciscoEnergywiseNeighborGroupSup1.setObjects(
    ("CISCO-ENERGYWISE-MIB", "cewNeighborDeviceType")
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup1.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise neighbor.")

ciscoEnergywiseEntityGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 13)
)
ciscoEnergywiseEntityGroupSup3.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewEntEnergyUsageCategory"),
        ("CISCO-ENERGYWISE-MIB", "cewEntEnergyUsageDirection"),
        ("CISCO-ENERGYWISE-MIB", "cewEntAllowSet"),
        ("CISCO-ENERGYWISE-MIB", "cewEntActivityCheck"),
        ("CISCO-ENERGYWISE-MIB", "cewAllowSet"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseEntityGroupSup3.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise event.")

ciscoEnergywiseNeighborGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 14)
)
ciscoEnergywiseNeighborGroupSup2.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewNeighborKeyword"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborConfiguredKeyword"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborName"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborConfiguredName"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborRoleDescription"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborConfiguredRoleDesc"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborEnergyLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborConfiguredLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborImportance"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborConfiguredImportance"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborEnergyUnits"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborEnergyUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborEnergyUsageCategory"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborEnergyUsageDirection"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborLevelMaxUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborLevelDeltaUsage"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborLevelUnits"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup2.setDescription("This group contains the collection of all the objects related to a Cisco EnergyWise neighbor.")

ciscoEnergywiseNeighborGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 15)
)
ciscoEnergywiseNeighborGroupSup3.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewNeighborMacAddress"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborPhysicalEntityId"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborParentPortIndex"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEnergywiseNeighborGroupSup3.setDescription("This group contains the collection of objects related to a Cisco EnergyWise neighbor that are endpoints.")


# Notification objects

cewLevelChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0, 1)
)
cewLevelChange.setObjects(
    ("CISCO-ENERGYWISE-MIB", "cewEntEnergyLevel")
)
if mibBuilder.loadTexts:
    cewLevelChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewLevelChange.setDescription("The SNMP entity generates the cewLevelChange when the value of cewEntityEnergyLevel has changed.")

cewNeighborAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0, 2)
)
cewNeighborAdded.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewNeighborId"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborType"))
)
if mibBuilder.loadTexts:
    cewNeighborAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewNeighborAdded.setDescription("The SNMP entity generates a ceweighborAdded when it discovers a Cisco EnergyWise entity neighbor.")

cewNeighborDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0, 3)
)
cewNeighborDeleted.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewNeighborId"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborType"))
)
if mibBuilder.loadTexts:
    cewNeighborDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewNeighborDeleted.setDescription("The SNMP entity generates a cewNeighborDeleted trap when an Cisco EnergyWise entity neighbor is deleted. A neighbor can be deleted in the following ways: 1. The neighbor lost its connection with the current Cisco EnergyWise entity. 2. The management station deletes a neighbor entry. 3. Another management interfaces (e.g., local console) deletes the static neighbor.")

cewEventOccured = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0, 4)
)
cewEventOccured.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewEventLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccuredErrorCode"))
)
if mibBuilder.loadTexts:
    cewEventOccured.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cewEventOccured.setDescription("The SNMP entity generates cewEventOccured when an Cisco EnergyWise event occurs.")

cewEventOccuredRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 0, 5)
)
cewEventOccuredRev1.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewEventLevel"),
        ("CISCO-ENERGYWISE-MIB", "cewEventImportance"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccuredErrorCode"))
)
if mibBuilder.loadTexts:
    cewEventOccuredRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewEventOccuredRev1.setDescription("The SNMP entity generates cewEventOccured when an Cisco EnergyWise event occurs.")


# Notifications groups

ciscoEnergywiseNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 5)
)
ciscoEnergywiseNotifGroup.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewLevelChange"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborAdded"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborDeleted"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccured"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseNotifGroup.setDescription("This group contains the collection of all the notifications for a Cisco EnergyWise Entity.")

cewEnergywiseNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 2, 10)
)
cewEnergywiseNotifGroupRev1.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "cewLevelChange"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborAdded"),
        ("CISCO-ENERGYWISE-MIB", "cewNeighborDeleted"),
        ("CISCO-ENERGYWISE-MIB", "cewEventOccuredRev1"))
)
if mibBuilder.loadTexts:
    cewEnergywiseNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cewEnergywiseNotifGroupRev1.setDescription("This group contains the collection of all the notifications for a Cisco EnergyWise Entity.")


# Agent capabilities


# Module compliance

ciscoEnergywiseMIBFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 1)
)
ciscoEnergywiseMIBFullCompliance.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullCompliance.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

ciscoEnergywiseMIBReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 2)
)
ciscoEnergywiseMIBReadOnlyCompliance.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyCompliance.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")

ciscoEnergywiseMIBFullComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 3)
)
ciscoEnergywiseMIBFullComplianceRev1.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev1.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

ciscoEnergywiseMIBReadOnlyComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 4)
)
ciscoEnergywiseMIBReadOnlyComplianceRev1.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev1.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")

ciscoEnergywiseMIBFullComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 5)
)
ciscoEnergywiseMIBFullComplianceRev2.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev2.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

ciscoEnergywiseMIBReadOnlyComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 6)
)
ciscoEnergywiseMIBReadOnlyComplianceRev2.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev2.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")

ciscoEnergywiseMIBFullComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 7)
)
ciscoEnergywiseMIBFullComplianceRev3.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev3.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

ciscoEnergywiseMIBReadOnlyComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 8)
)
ciscoEnergywiseMIBReadOnlyComplianceRev3.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev3.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")

ciscoEnergywiseMIBFullComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 9)
)
ciscoEnergywiseMIBFullComplianceRev4.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBFullComplianceRev4.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB.")

ciscoEnergywiseMIBReadOnlyComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 683, 2, 1, 10)
)
ciscoEnergywiseMIBReadOnlyComplianceRev4.setObjects(
      *(("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNotifEnableGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseActivationGroup"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEventGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "cewEnergywiseNotifGroupRev1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup1"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseEntityGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup2"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseNeighborGroupSup3"),
        ("CISCO-ENERGYWISE-MIB", "ciscoEnergywiseProxyGroup"))
)
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnergywiseMIBReadOnlyComplianceRev4.setDescription("When this MIB is implemented without support for read-create (i.e. in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but can not be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENERGYWISE-MIB",
    **{"EnergywiseLevel": EnergywiseLevel,
       "EnergywiseId": EnergywiseId,
       "EnergywisePowerUnits": EnergywisePowerUnits,
       "EnergywiseKeywordList": EnergywiseKeywordList,
       "ciscoEnergywiseMIB": ciscoEnergywiseMIB,
       "ciscoEnergywiseMIBNotifs": ciscoEnergywiseMIBNotifs,
       "cewLevelChange": cewLevelChange,
       "cewNeighborAdded": cewNeighborAdded,
       "cewNeighborDeleted": cewNeighborDeleted,
       "cewEventOccured": cewEventOccured,
       "cewEventOccuredRev1": cewEventOccuredRev1,
       "ciscoEnergywiseMIBObjects": ciscoEnergywiseMIBObjects,
       "cewDeviceId": cewDeviceId,
       "cewDeviceNeighborCount": cewDeviceNeighborCount,
       "cewDomainName": cewDomainName,
       "cewMaxImportance": cewMaxImportance,
       "cewMaxImportanceId": cewMaxImportanceId,
       "cewEntTable": cewEntTable,
       "cewEntEntry": cewEntEntry,
       "cewEntNannyVector": cewEntNannyVector,
       "cewEntNeighborIndex": cewEntNeighborIndex,
       "cewEntKeyword": cewEntKeyword,
       "cewEntName": cewEntName,
       "cewEntRoleDescription": cewEntRoleDescription,
       "cewEntFullName": cewEntFullName,
       "cewEntEnergyUnits": cewEntEnergyUnits,
       "cewEntEnergyUsage": cewEntEnergyUsage,
       "cewEntEnergyUsageCaliber": cewEntEnergyUsageCaliber,
       "cewEntEnergyLevel": cewEntEnergyLevel,
       "cewEntEnergyUsageProvisioned": cewEntEnergyUsageProvisioned,
       "cewEntImportanceInt": cewEntImportanceInt,
       "cewEntImportanceExt": cewEntImportanceExt,
       "cewEntImportanceRelative": cewEntImportanceRelative,
       "cewEntImportanceParentId": cewEntImportanceParentId,
       "cewEntParentId": cewEntParentId,
       "cewEntAdminStatus": cewEntAdminStatus,
       "cewEntOperStatus": cewEntOperStatus,
       "cewEntConfiguredLevel": cewEntConfiguredLevel,
       "cewEntEnergyUsageCategory": cewEntEnergyUsageCategory,
       "cewEntEnergyUsageDirection": cewEntEnergyUsageDirection,
       "cewEntAllowSet": cewEntAllowSet,
       "cewEntActivityCheck": cewEntActivityCheck,
       "cewLevelTable": cewLevelTable,
       "cewLevelEntry": cewLevelEntry,
       "cewLevelIndex": cewLevelIndex,
       "cewLevelMaxUsage": cewLevelMaxUsage,
       "cewLevelDeltaUsage": cewLevelDeltaUsage,
       "cewLevelUnits": cewLevelUnits,
       "cewProxyTable": cewProxyTable,
       "cewProxyEntry": cewProxyEntry,
       "cewProxyId": cewProxyId,
       "cewProxyAddressType": cewProxyAddressType,
       "cewProxyAddress": cewProxyAddress,
       "cewProxyPort": cewProxyPort,
       "cewProxyClass": cewProxyClass,
       "cewProxyStorage": cewProxyStorage,
       "cewProxyStatus": cewProxyStatus,
       "cewNeighborTable": cewNeighborTable,
       "cewNeighborEntry": cewNeighborEntry,
       "cewNeighborIndex": cewNeighborIndex,
       "cewNeighborId": cewNeighborId,
       "cewNeighborType": cewNeighborType,
       "cewNeighborHeartBeat": cewNeighborHeartBeat,
       "cewNeighborStorage": cewNeighborStorage,
       "cewNeighborStatus": cewNeighborStatus,
       "cewNeighborDeviceType": cewNeighborDeviceType,
       "cewNeighborKeyword": cewNeighborKeyword,
       "cewNeighborConfiguredKeyword": cewNeighborConfiguredKeyword,
       "cewNeighborName": cewNeighborName,
       "cewNeighborConfiguredName": cewNeighborConfiguredName,
       "cewNeighborRoleDescription": cewNeighborRoleDescription,
       "cewNeighborConfiguredRoleDesc": cewNeighborConfiguredRoleDesc,
       "cewNeighborEnergyLevel": cewNeighborEnergyLevel,
       "cewNeighborConfiguredLevel": cewNeighborConfiguredLevel,
       "cewNeighborImportance": cewNeighborImportance,
       "cewNeighborConfiguredImportance": cewNeighborConfiguredImportance,
       "cewNeighborEnergyUnits": cewNeighborEnergyUnits,
       "cewNeighborEnergyUsage": cewNeighborEnergyUsage,
       "cewNeighborEnergyUsageCategory": cewNeighborEnergyUsageCategory,
       "cewNeighborEnergyUsageDirection": cewNeighborEnergyUsageDirection,
       "cewNeighborMacAddress": cewNeighborMacAddress,
       "cewNeighborPhysicalEntityId": cewNeighborPhysicalEntityId,
       "cewNeighborParentPortIndex": cewNeighborParentPortIndex,
       "cewEventTable": cewEventTable,
       "cewEventEntry": cewEventEntry,
       "cewEventIndex": cewEventIndex,
       "cewEventLevel": cewEventLevel,
       "cewEventRecurrence": cewEventRecurrence,
       "cewEventTime": cewEventTime,
       "cewEventStorage": cewEventStorage,
       "cewEventStatus": cewEventStatus,
       "cewEventImportance": cewEventImportance,
       "cewLevelChangeNotifEnable": cewLevelChangeNotifEnable,
       "cewNeighborAddedNotifEnable": cewNeighborAddedNotifEnable,
       "cewNeighborDeletedNotifEnable": cewNeighborDeletedNotifEnable,
       "cewEventOccuredNotifEnable": cewEventOccuredNotifEnable,
       "cewEventOccuredErrorCode": cewEventOccuredErrorCode,
       "cewManagementSecret": cewManagementSecret,
       "cewEndPointSecret": cewEndPointSecret,
       "cewDomainSecret": cewDomainSecret,
       "cewProtocol": cewProtocol,
       "cewAddressType": cewAddressType,
       "cewAddress": cewAddress,
       "cewPort": cewPort,
       "cewEnable": cewEnable,
       "cewVersion": cewVersion,
       "cewDeviceTotalUsage": cewDeviceTotalUsage,
       "cewDeviceTotalUsageUnits": cewDeviceTotalUsageUnits,
       "cewDeviceType": cewDeviceType,
       "cewAllowSet": cewAllowSet,
       "cewNeighborLevelTable": cewNeighborLevelTable,
       "cewNeighborLevelEntry": cewNeighborLevelEntry,
       "cewNeighborLevelIndex": cewNeighborLevelIndex,
       "cewNeighborLevelMaxUsage": cewNeighborLevelMaxUsage,
       "cewNeighborLevelDeltaUsage": cewNeighborLevelDeltaUsage,
       "cewNeighborLevelUnits": cewNeighborLevelUnits,
       "ciscoEnergywiseMIBConform": ciscoEnergywiseMIBConform,
       "ciscoEnergywiseMIBCompliances": ciscoEnergywiseMIBCompliances,
       "ciscoEnergywiseMIBFullCompliance": ciscoEnergywiseMIBFullCompliance,
       "ciscoEnergywiseMIBReadOnlyCompliance": ciscoEnergywiseMIBReadOnlyCompliance,
       "ciscoEnergywiseMIBFullComplianceRev1": ciscoEnergywiseMIBFullComplianceRev1,
       "ciscoEnergywiseMIBReadOnlyComplianceRev1": ciscoEnergywiseMIBReadOnlyComplianceRev1,
       "ciscoEnergywiseMIBFullComplianceRev2": ciscoEnergywiseMIBFullComplianceRev2,
       "ciscoEnergywiseMIBReadOnlyComplianceRev2": ciscoEnergywiseMIBReadOnlyComplianceRev2,
       "ciscoEnergywiseMIBFullComplianceRev3": ciscoEnergywiseMIBFullComplianceRev3,
       "ciscoEnergywiseMIBReadOnlyComplianceRev3": ciscoEnergywiseMIBReadOnlyComplianceRev3,
       "ciscoEnergywiseMIBFullComplianceRev4": ciscoEnergywiseMIBFullComplianceRev4,
       "ciscoEnergywiseMIBReadOnlyComplianceRev4": ciscoEnergywiseMIBReadOnlyComplianceRev4,
       "ciscoEnergywiseMIBGroups": ciscoEnergywiseMIBGroups,
       "ciscoEnergywiseEntityGroup": ciscoEnergywiseEntityGroup,
       "ciscoEnergywiseNeighborGroup": ciscoEnergywiseNeighborGroup,
       "ciscoEnergywiseEventGroup": ciscoEnergywiseEventGroup,
       "ciscoEnergywiseProxyGroup": ciscoEnergywiseProxyGroup,
       "ciscoEnergywiseNotifGroup": ciscoEnergywiseNotifGroup,
       "ciscoEnergywiseNotifEnableGroup": ciscoEnergywiseNotifEnableGroup,
       "ciscoEnergywiseActivationGroup": ciscoEnergywiseActivationGroup,
       "ciscoEnergywiseEntityGroupSup1": ciscoEnergywiseEntityGroupSup1,
       "ciscoEnergywiseEventGroupSup1": ciscoEnergywiseEventGroupSup1,
       "cewEnergywiseNotifGroupRev1": cewEnergywiseNotifGroupRev1,
       "ciscoEnergywiseEntityGroupSup2": ciscoEnergywiseEntityGroupSup2,
       "ciscoEnergywiseNeighborGroupSup1": ciscoEnergywiseNeighborGroupSup1,
       "ciscoEnergywiseEntityGroupSup3": ciscoEnergywiseEntityGroupSup3,
       "ciscoEnergywiseNeighborGroupSup2": ciscoEnergywiseNeighborGroupSup2,
       "ciscoEnergywiseNeighborGroupSup3": ciscoEnergywiseNeighborGroupSup3}
)
