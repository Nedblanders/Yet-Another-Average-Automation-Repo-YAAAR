# SNMP MIB module (CISCO-SERVICE-CONTROL-ATTACK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROL-ATTACK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:42 2026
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

(entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalName")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoServiceControlAttackMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693)
)
if mibBuilder.loadTexts:
    ciscoServiceControlAttackMIB.setRevisions(
        ("2013-08-16 00:00",
         "2009-05-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoServiceControlAttackMIB.setLastUpdated("201308160000Z")
if mibBuilder.loadTexts:
    ciscoServiceControlAttackMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControlAttackMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControlAttackMIB.setDescription("This MIB provides data related to different types of attacks detected by a service control entity. A service control entity is a network device which monitors and controls traffic. The service control entity is used as a platform for different service control applications which may perform monitoring operations beyond packet counting and delve deeper into the contents of network traffic. It provides programmable stateful inspection of bidirectional traffic flows and maps these flows with user/subscriber ownership. An attack is a malicious network activity with certain traffic characteristics and which is targeted on a certain network entity. An attack can be identified by its type, direction, source address, destination address and ports. Once an attack is detected, an attack filter is activated based on the type of the attack and corresponding actions are taken in the monitored network - this is referred to as attack start. For example the attack filter can drop the attacking traffic. When the attack detector identifies that the attack characteristics are no longer exist, it ends the mitigation action - what is referred to as attack end. The attack mitigation action is also referred to as attack filtering in this MIB. The time duration of attack filtering between attack start to attack end along with the direction (upstream, downstream) is also maintained by the service control entity. Attack filtering can be applied from the subscriber side to the network side, in the upstream direction. The downstream attack filtering is done from the network side to the subscriber side. This MIB also defines notifications generated by the service control entity when an attack is detected on a monitored network.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CscaAttackType(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "A value which identifies the various attack types which may be detected by the service control entity."


# MIB Managed Objects in the order of their OIDs

_CiscoServiceControlAttackMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoServiceControlAttackMIBNotifs = _CiscoServiceControlAttackMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 0)
)
_CiscoServiceControlAttackMIBObjects_ObjectIdentity = ObjectIdentity
ciscoServiceControlAttackMIBObjects = _CiscoServiceControlAttackMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1)
)
_CscaFilterMIBObjects_ObjectIdentity = ObjectIdentity
cscaFilterMIBObjects = _CscaFilterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1)
)
_CscaType_Type = CscaAttackType
_CscaType_Object = MibScalar
cscaType = _CscaType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 1),
    _CscaType_Type()
)
cscaType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaType.setStatus("current")
if mibBuilder.loadTexts:
    cscaType.setDescription("This object indicates the type of an attack detected and reported by the service control entity. There are numerous attack types, based on the service control entity's definition. The service control entity monitors and mitigates a predefined set of attack type. The value of this object should be used as index to table cscaTypeTable in order to query for information regarding this attack type, such as its name and other statistics.")
_CscaSourceAddressType_Type = InetAddressType
_CscaSourceAddressType_Object = MibScalar
cscaSourceAddressType = _CscaSourceAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 2),
    _CscaSourceAddressType_Type()
)
cscaSourceAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaSourceAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cscaSourceAddressType.setDescription("This object indicates the address type for cscaSourceAddress.")
_CscaSourceAddress_Type = InetAddress
_CscaSourceAddress_Object = MibScalar
cscaSourceAddress = _CscaSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 3),
    _CscaSourceAddress_Type()
)
cscaSourceAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaSourceAddress.setStatus("current")
if mibBuilder.loadTexts:
    cscaSourceAddress.setDescription("This object indicates the network address that is the source end point of this attack.")
_CscaDestinationAddressType_Type = InetAddressType
_CscaDestinationAddressType_Object = MibScalar
cscaDestinationAddressType = _CscaDestinationAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 4),
    _CscaDestinationAddressType_Type()
)
cscaDestinationAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaDestinationAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cscaDestinationAddressType.setDescription("This object indicates the address type for cscaDestinationAddress.")
_CscaDestinationAddress_Type = InetAddress
_CscaDestinationAddress_Object = MibScalar
cscaDestinationAddress = _CscaDestinationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 5),
    _CscaDestinationAddress_Type()
)
cscaDestinationAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaDestinationAddress.setStatus("current")
if mibBuilder.loadTexts:
    cscaDestinationAddress.setDescription("This object indicates the network address that is the destination end point of this attack.")
_CscaAttackedPort_Type = InetPortNumber
_CscaAttackedPort_Object = MibScalar
cscaAttackedPort = _CscaAttackedPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 6),
    _CscaAttackedPort_Type()
)
cscaAttackedPort.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaAttackedPort.setStatus("current")
if mibBuilder.loadTexts:
    cscaAttackedPort.setDescription("This object indicates the port on which this attack occurs, if relevant for this type of attack.")


class _CscaFilterStatus_Type(Integer32):
    """Custom type cscaFilterStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("activated", 1),
          ("deactivated", 2))
    )


_CscaFilterStatus_Type.__name__ = "Integer32"
_CscaFilterStatus_Object = MibScalar
cscaFilterStatus = _CscaFilterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 7),
    _CscaFilterStatus_Type()
)
cscaFilterStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cscaFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cscaFilterStatus.setDescription("This object indicates the status of the filter for this attack. The values for this object are '1' (activated) and '2' (de-activated).")
_CscaNotifsEnabled_Type = TruthValue
_CscaNotifsEnabled_Object = MibScalar
cscaNotifsEnabled = _CscaNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 8),
    _CscaNotifsEnabled_Type()
)
cscaNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscaNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cscaNotifsEnabled.setDescription("This object specifies whether the system generates the cscaFilterChange notification.")
_CscaLastDiscontinuityTimeStamp_Type = TimeStamp
_CscaLastDiscontinuityTimeStamp_Object = MibScalar
cscaLastDiscontinuityTimeStamp = _CscaLastDiscontinuityTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 9),
    _CscaLastDiscontinuityTimeStamp_Type()
)
cscaLastDiscontinuityTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaLastDiscontinuityTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cscaLastDiscontinuityTimeStamp.setDescription("This object indicates the value of sysUpTime when the last discontinuity occurred.")


class _CscaGlobalAttackType_Type(Integer32):
    """Custom type cscaGlobalAttackType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("icmpAttack", 1),
          ("udpAttack", 2),
          ("udpFragmentAttack", 3),
          ("tcpSynAttack", 4),
          ("tcpRstAttack", 5),
          ("tcpFragmentAttack", 6),
          ("tcpNonSynAttack", 7))
    )


_CscaGlobalAttackType_Type.__name__ = "Integer32"
_CscaGlobalAttackType_Object = MibScalar
cscaGlobalAttackType = _CscaGlobalAttackType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 10),
    _CscaGlobalAttackType_Type()
)
cscaGlobalAttackType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaGlobalAttackType.setStatus("current")
if mibBuilder.loadTexts:
    cscaGlobalAttackType.setDescription("This object indicates the type of a global attack detected and reported by the service control entity. The list of the various global attack are: ICMP attack(1) UDP attack(2) UDP fragment attack(3) TCP SYN Attack(4) TCP RST Attack(5) TCP fragment Attack(6) TCP NON-SYN Attack(7)")
_CscaGlobalAttackNotifsEnabled_Type = TruthValue
_CscaGlobalAttackNotifsEnabled_Object = MibScalar
cscaGlobalAttackNotifsEnabled = _CscaGlobalAttackNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 1, 11),
    _CscaGlobalAttackNotifsEnabled_Type()
)
cscaGlobalAttackNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cscaGlobalAttackNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cscaGlobalAttackNotifsEnabled.setDescription("This object specifies whether the system generates the cscaGlobalAttackFilterChange notification. Setting this object value to 'true' will enable generation of cscaGlobalAttackFilterChange notification. Setting this object value to 'false' will disable generation of cscaGlobalAttackFilterChange notification.")
_CscaTypeTable_Object = MibTable
cscaTypeTable = _CscaTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2)
)
if mibBuilder.loadTexts:
    cscaTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeTable.setDescription("This table lists the aggregated statistics for each detected attack in a network controlled by a service control entity.")
_CscaTypeEntry_Object = MibTableRow
cscaTypeEntry = _CscaTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1)
)
cscaTypeEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeIndex"),
)
if mibBuilder.loadTexts:
    cscaTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeEntry.setDescription("This entry contains information for an attack detected by the service control entity. The service control entity can report a number of attack types, the cscaTypeTable is created during the initialization of the service control entity and is valid while the service control entity is operational.")


class _CscaTypeIndex_Type(CscaAttackType):
    """Custom type cscaTypeIndex based on CscaAttackType"""
    subtypeSpec = CscaAttackType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CscaTypeIndex_Type.__name__ = "CscaAttackType"
_CscaTypeIndex_Object = MibTableColumn
cscaTypeIndex = _CscaTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 1),
    _CscaTypeIndex_Type()
)
cscaTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscaTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeIndex.setDescription("This object uniquely identifies the attack type.")
_CscaTypeCurrentNumAttacks_Type = Gauge32
_CscaTypeCurrentNumAttacks_Object = MibTableColumn
cscaTypeCurrentNumAttacks = _CscaTypeCurrentNumAttacks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 2),
    _CscaTypeCurrentNumAttacks_Type()
)
cscaTypeCurrentNumAttacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeCurrentNumAttacks.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeCurrentNumAttacks.setUnits("attacks")
if mibBuilder.loadTexts:
    cscaTypeCurrentNumAttacks.setDescription("This object indicates the current number of ongoing attacks of this type, that the service control entity has detected in the network.")
_CscaTypeTotalNumAttacks_Type = Counter32
_CscaTypeTotalNumAttacks_Object = MibTableColumn
cscaTypeTotalNumAttacks = _CscaTypeTotalNumAttacks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 3),
    _CscaTypeTotalNumAttacks_Type()
)
cscaTypeTotalNumAttacks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeTotalNumAttacks.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeTotalNumAttacks.setUnits("attacks")
if mibBuilder.loadTexts:
    cscaTypeTotalNumAttacks.setDescription("This object indicates the total number of attacks of this type since the last discontinuity.")
_CscaTypeTotalNumFlows_Type = Counter64
_CscaTypeTotalNumFlows_Object = MibTableColumn
cscaTypeTotalNumFlows = _CscaTypeTotalNumFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 4),
    _CscaTypeTotalNumFlows_Type()
)
cscaTypeTotalNumFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeTotalNumFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeTotalNumFlows.setUnits("IP flows")
if mibBuilder.loadTexts:
    cscaTypeTotalNumFlows.setDescription("This object indicates the total number of IP flows on which this type of attack has been detected, since the last discontinuity.")
_CscaTypeTotalNumSeconds_Type = Counter32
_CscaTypeTotalNumSeconds_Object = MibTableColumn
cscaTypeTotalNumSeconds = _CscaTypeTotalNumSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 5),
    _CscaTypeTotalNumSeconds_Type()
)
cscaTypeTotalNumSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeTotalNumSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeTotalNumSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cscaTypeTotalNumSeconds.setDescription("This object indicates the accumulated duration in seconds belonging to this attack type, since the last discontinuity.")
_CscaTypeOriginatedByNetworkSide_Type = TruthValue
_CscaTypeOriginatedByNetworkSide_Object = MibTableColumn
cscaTypeOriginatedByNetworkSide = _CscaTypeOriginatedByNetworkSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 6),
    _CscaTypeOriginatedByNetworkSide_Type()
)
cscaTypeOriginatedByNetworkSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeOriginatedByNetworkSide.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeOriginatedByNetworkSide.setDescription("This object indicates whether this attack type is originated from the Network side or from the Subscriber side.")
_CscaTypeProtocol_Type = Integer32
_CscaTypeProtocol_Object = MibTableColumn
cscaTypeProtocol = _CscaTypeProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 7),
    _CscaTypeProtocol_Type()
)
cscaTypeProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeProtocol.setDescription("This enumerated object indicates the protocol type for this type of attack (TCP/UDP/ICMP/etc). The values for this object are: (1) TCP (2) UDP (3) ICMP (4) Other")
_CscaTypeIsPortSpecific_Type = TruthValue
_CscaTypeIsPortSpecific_Object = MibTableColumn
cscaTypeIsPortSpecific = _CscaTypeIsPortSpecific_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 8),
    _CscaTypeIsPortSpecific_Type()
)
cscaTypeIsPortSpecific.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeIsPortSpecific.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeIsPortSpecific.setDescription("This object indicates whether the attack type is port-specific or not.")
_CscaTypeIPsDetected_Type = Integer32
_CscaTypeIPsDetected_Object = MibTableColumn
cscaTypeIPsDetected = _CscaTypeIPsDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 2, 1, 9),
    _CscaTypeIPsDetected_Type()
)
cscaTypeIPsDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaTypeIPsDetected.setStatus("current")
if mibBuilder.loadTexts:
    cscaTypeIPsDetected.setDescription("This object indicates which IPs are detected in this type of attack. The enumerated values are: (1) Originating Side IP is detected. (2) Attacked Side IP is detected. (3) Both side IPs are detected.")
_CscaInfoTable_Object = MibTable
cscaInfoTable = _CscaInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3)
)
if mibBuilder.loadTexts:
    cscaInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoTable.setDescription("This table lists information for attack mitigation, also referred to as attack filtering, done by a service control entity in the monitored network.")
_CscaInfoEntry_Object = MibTableRow
cscaInfoEntry = _CscaInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3, 1)
)
cscaInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cscaInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoEntry.setDescription("This entry contains information about attack mitigation done by a physical service control entity, for attacks which it has detected.")
_CscaInfoUpStreamAttackFilteringTime_Type = Counter32
_CscaInfoUpStreamAttackFilteringTime_Object = MibTableColumn
cscaInfoUpStreamAttackFilteringTime = _CscaInfoUpStreamAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3, 1, 1),
    _CscaInfoUpStreamAttackFilteringTime_Type()
)
cscaInfoUpStreamAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaInfoUpStreamAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoUpStreamAttackFilteringTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cscaInfoUpStreamAttackFilteringTime.setDescription("This object indicates the cumulative time during which attacks in the up-stream direction were filtered.")
_CscaInfoUpStreamLastAttackFilteringTime_Type = TimeInterval
_CscaInfoUpStreamLastAttackFilteringTime_Object = MibTableColumn
cscaInfoUpStreamLastAttackFilteringTime = _CscaInfoUpStreamLastAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3, 1, 2),
    _CscaInfoUpStreamLastAttackFilteringTime_Type()
)
cscaInfoUpStreamLastAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaInfoUpStreamLastAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoUpStreamLastAttackFilteringTime.setDescription("This object indicates the time since the previous attack in the upstream direction has ended. Attack end is reached when the service control entity attack detector identifies that the attack characteristics (like high flow rate) no longer exist, and the attack is suppressed in the up-stream traffic.")
_CscaInfoDownStreamAttackFilteringTime_Type = Counter32
_CscaInfoDownStreamAttackFilteringTime_Object = MibTableColumn
cscaInfoDownStreamAttackFilteringTime = _CscaInfoDownStreamAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3, 1, 3),
    _CscaInfoDownStreamAttackFilteringTime_Type()
)
cscaInfoDownStreamAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaInfoDownStreamAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoDownStreamAttackFilteringTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cscaInfoDownStreamAttackFilteringTime.setDescription("This object indicates the cumulative time during which attacks in the down-stream direction were filtered.")
_CscaInfoDownStreamLastAttackFilteringTime_Type = TimeInterval
_CscaInfoDownStreamLastAttackFilteringTime_Object = MibTableColumn
cscaInfoDownStreamLastAttackFilteringTime = _CscaInfoDownStreamLastAttackFilteringTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 1, 3, 1, 4),
    _CscaInfoDownStreamLastAttackFilteringTime_Type()
)
cscaInfoDownStreamLastAttackFilteringTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscaInfoDownStreamLastAttackFilteringTime.setStatus("current")
if mibBuilder.loadTexts:
    cscaInfoDownStreamLastAttackFilteringTime.setDescription("This object indicates the time since the previous attack in the downstream direction has ended. Attack end is reached when the service control entity attack detector identifies that the attack characteristics (like high flow rate) no longer exist, and the attack is suppressed in the down-stream traffic.")
_CiscoServiceControlAttackMIBConform_ObjectIdentity = ObjectIdentity
ciscoServiceControlAttackMIBConform = _CiscoServiceControlAttackMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2)
)
_CscaMIBCompliances_ObjectIdentity = ObjectIdentity
cscaMIBCompliances = _CscaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 1)
)
_CscaMIBGroups_ObjectIdentity = ObjectIdentity
cscaMIBGroups = _CscaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2)
)

# Managed Objects groups

cscaMIBAttackTypeObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 1)
)
cscaMIBAttackTypeObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeCurrentNumAttacks"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeTotalNumAttacks"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeTotalNumFlows"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeTotalNumSeconds"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeOriginatedByNetworkSide"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeProtocol"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeIsPortSpecific"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeIPsDetected"))
)
if mibBuilder.loadTexts:
    cscaMIBAttackTypeObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscaMIBAttackTypeObjectGroup.setDescription("A collection of objects which provides attack information.")

cscaMIBAttackInfoObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 2)
)
cscaMIBAttackInfoObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaInfoUpStreamAttackFilteringTime"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaInfoUpStreamLastAttackFilteringTime"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaInfoDownStreamAttackFilteringTime"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaInfoDownStreamLastAttackFilteringTime"))
)
if mibBuilder.loadTexts:
    cscaMIBAttackInfoObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscaMIBAttackInfoObjectGroup.setDescription("A collection of objects which provides attack filtering times for upstream and down stream attacks.")

cscaFilterObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 4)
)
cscaFilterObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaAttackedPort"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterStatus"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaLastDiscontinuityTimeStamp"))
)
if mibBuilder.loadTexts:
    cscaFilterObjectGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cscaFilterObjectGroup.setDescription("A collection of objects which define each attack filter and its status. cscaFilterObjectGroup object is superseded by cscaFilterObjectGroupRev1.")

cscaMIBNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 5)
)
cscaMIBNotifControlGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaNotifsEnabled")
)
if mibBuilder.loadTexts:
    cscaMIBNotifControlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cscaMIBNotifControlGroup.setDescription("A collection of object(s) to control the enable/disable state of notification generation. cscaMIBNotifControlGroup object is superseded by cscaMIBNotifControlGroupRev1.")

cscaFilterObjectGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 7)
)
cscaFilterObjectGroupRev1.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaAttackedPort"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterStatus"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaLastDiscontinuityTimeStamp"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaGlobalAttackType"))
)
if mibBuilder.loadTexts:
    cscaFilterObjectGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cscaFilterObjectGroupRev1.setDescription("A collection of objects which define each attack filter and its status.")

cscaMIBNotifControlGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 8)
)
cscaMIBNotifControlGroupRev1.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaNotifsEnabled"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaGlobalAttackNotifsEnabled"))
)
if mibBuilder.loadTexts:
    cscaMIBNotifControlGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cscaMIBNotifControlGroupRev1.setDescription("A collection of object(s) to control the enable/disable state of notification generation.")


# Notification objects

cscaFilterChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 0, 1)
)
cscaFilterChange.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaSourceAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddressType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaDestinationAddress"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaAttackedPort"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterStatus"))
)
if mibBuilder.loadTexts:
    cscaFilterChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscaFilterChange.setDescription("The system generates this notification to indicate that the cscaFilterStatus of the attack filter for cscaType has changed due to the reason determined by cscaDescription. The system limits the generation of this notifications for the same cscaType to a five-second interval.")

cscaGlobalAttackFilterChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 0, 2)
)
cscaGlobalAttackFilterChange.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaGlobalAttackType"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterStatus"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaTypeOriginatedByNetworkSide"))
)
if mibBuilder.loadTexts:
    cscaGlobalAttackFilterChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscaGlobalAttackFilterChange.setDescription("The notification is generated when a start or end of a global attack is detected in the system. Below fields are sent with the trap: entPhysicalName indicates the name of the originating physical entity. cscaGlobalAttackType indicates the type of the global attack. cscaFilterStatus indicates whether the global attack is started or ended ie. the attack filter status is activated or deactivated. cscaTypeOriginatedByNetworkSide indicates the origin/source of the attack, whether it originated from network or subscriber side.")


# Notifications groups

cscaMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 3)
)
cscaMIBNotificationGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterChange")
)
if mibBuilder.loadTexts:
    cscaMIBNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cscaMIBNotificationGroup.setDescription("A collection of notification which provides status change information for attack filters. cscaMIBNotificationGroup object is superseded by cscaMIBNotificationGroupRev1.")

cscaMIBNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 2, 6)
)
cscaMIBNotificationGroupRev1.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterChange"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaGlobalAttackFilterChange"))
)
if mibBuilder.loadTexts:
    cscaMIBNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscaMIBNotificationGroupRev1.setDescription("A collection of notification which provides status change information for both specific IP and global attack filters.")


# Agent capabilities


# Module compliance

cscaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 1, 1)
)
cscaMIBCompliance.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBAttackTypeObjectGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBNotificationGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBAttackInfoObjectGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterObjectGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBNotifControlGroup"))
)
if mibBuilder.loadTexts:
    cscaMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cscaMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")

cscaMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 693, 2, 1, 2)
)
cscaMIBComplianceRev1.setObjects(
      *(("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBAttackTypeObjectGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBNotificationGroupRev1"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBAttackInfoObjectGroup"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaFilterObjectGroupRev1"),
        ("CISCO-SERVICE-CONTROL-ATTACK-MIB", "cscaMIBNotifControlGroupRev1"))
)
if mibBuilder.loadTexts:
    cscaMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscaMIBComplianceRev1.setDescription("The compliance statement for SNMP Agents which implement this generic filter (both Specific IP and global attack) MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROL-ATTACK-MIB",
    **{"CscaAttackType": CscaAttackType,
       "ciscoServiceControlAttackMIB": ciscoServiceControlAttackMIB,
       "ciscoServiceControlAttackMIBNotifs": ciscoServiceControlAttackMIBNotifs,
       "cscaFilterChange": cscaFilterChange,
       "cscaGlobalAttackFilterChange": cscaGlobalAttackFilterChange,
       "ciscoServiceControlAttackMIBObjects": ciscoServiceControlAttackMIBObjects,
       "cscaFilterMIBObjects": cscaFilterMIBObjects,
       "cscaType": cscaType,
       "cscaSourceAddressType": cscaSourceAddressType,
       "cscaSourceAddress": cscaSourceAddress,
       "cscaDestinationAddressType": cscaDestinationAddressType,
       "cscaDestinationAddress": cscaDestinationAddress,
       "cscaAttackedPort": cscaAttackedPort,
       "cscaFilterStatus": cscaFilterStatus,
       "cscaNotifsEnabled": cscaNotifsEnabled,
       "cscaLastDiscontinuityTimeStamp": cscaLastDiscontinuityTimeStamp,
       "cscaGlobalAttackType": cscaGlobalAttackType,
       "cscaGlobalAttackNotifsEnabled": cscaGlobalAttackNotifsEnabled,
       "cscaTypeTable": cscaTypeTable,
       "cscaTypeEntry": cscaTypeEntry,
       "cscaTypeIndex": cscaTypeIndex,
       "cscaTypeCurrentNumAttacks": cscaTypeCurrentNumAttacks,
       "cscaTypeTotalNumAttacks": cscaTypeTotalNumAttacks,
       "cscaTypeTotalNumFlows": cscaTypeTotalNumFlows,
       "cscaTypeTotalNumSeconds": cscaTypeTotalNumSeconds,
       "cscaTypeOriginatedByNetworkSide": cscaTypeOriginatedByNetworkSide,
       "cscaTypeProtocol": cscaTypeProtocol,
       "cscaTypeIsPortSpecific": cscaTypeIsPortSpecific,
       "cscaTypeIPsDetected": cscaTypeIPsDetected,
       "cscaInfoTable": cscaInfoTable,
       "cscaInfoEntry": cscaInfoEntry,
       "cscaInfoUpStreamAttackFilteringTime": cscaInfoUpStreamAttackFilteringTime,
       "cscaInfoUpStreamLastAttackFilteringTime": cscaInfoUpStreamLastAttackFilteringTime,
       "cscaInfoDownStreamAttackFilteringTime": cscaInfoDownStreamAttackFilteringTime,
       "cscaInfoDownStreamLastAttackFilteringTime": cscaInfoDownStreamLastAttackFilteringTime,
       "ciscoServiceControlAttackMIBConform": ciscoServiceControlAttackMIBConform,
       "cscaMIBCompliances": cscaMIBCompliances,
       "cscaMIBCompliance": cscaMIBCompliance,
       "cscaMIBComplianceRev1": cscaMIBComplianceRev1,
       "cscaMIBGroups": cscaMIBGroups,
       "cscaMIBAttackTypeObjectGroup": cscaMIBAttackTypeObjectGroup,
       "cscaMIBAttackInfoObjectGroup": cscaMIBAttackInfoObjectGroup,
       "cscaMIBNotificationGroup": cscaMIBNotificationGroup,
       "cscaFilterObjectGroup": cscaFilterObjectGroup,
       "cscaMIBNotifControlGroup": cscaMIBNotifControlGroup,
       "cscaMIBNotificationGroupRev1": cscaMIBNotificationGroupRev1,
       "cscaFilterObjectGroupRev1": cscaFilterObjectGroupRev1,
       "cscaMIBNotifControlGroupRev1": cscaMIBNotifControlGroupRev1}
)
