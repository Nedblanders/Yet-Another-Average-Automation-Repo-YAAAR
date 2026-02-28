# SNMP MIB module (CISCO-CASA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CASA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:49 2026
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
 CiscoPort) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoIpProtocol",
    "CiscoPort")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCasaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122)
)
if mibBuilder.loadTexts:
    ciscoCasaMIB.setRevisions(
        ("2002-09-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCasaMIB.setLastUpdated("200209180000Z")
if mibBuilder.loadTexts:
    ciscoCasaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCasaMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-casa@cisco.com")
if mibBuilder.loadTexts:
    ciscoCasaMIB.setDescription("This MIB contains the basic objects for managing a Cisco Appliance Services Architecture (CASA) Entity. A CASA Entity can be a Manager or a Forwarding Agent as defined below. The basic objects included in this mib are those to configure CASA, retrieve CASA's state and information about the fixed affinity cache. The following gives a list of definitions and a description of how Service Managers and Forwarding Agents interact. For a more detailed description, see the Cisco Appliance Services Architecture (CASA) document. CASA is a protocol allowing software entities (called Appliances, examples are web caches, firewalls, load balancers) to control the behavior of network hardware devices (called Forwarding Agents, examples are switches or routers) by providing a set of rules used to handle network traffic. A Network Appliance (referred to as an Appliance) is any subsystem whose purpose is to provide a specific additional value-added service to the network device, and could be implemented as a standalone box, a line card or processor card, or a software subsystem. Examples of Network Appliances would include Load Balancers, WebCaches, and Firewalls. An Appliance tells Fowarding Agents how to handle packets based on their source and destination IP addresses and ports, and IP protocol fields. This set of information is called an Affinity. A Service Manager is an Appliance that requests packet flows from Forwarding Agents through CASA. A Real Server is a physical computing engine or part of that physical computing engine that offers one or more application services to a set of clients in the network. A packet flow is a TCP connection or a sequence of UDP packets between a client and a specific Real Server, pertaining to a specific application. Flows are represented by entries in the affinity cache tables. The Service Manager requests packet flows from Forwarding Agents by sending Affinities which contains wildcards on some of the Affinity fields. Affinities that contain wildcards in some of the fields are called Wildcard Affinities. The Service Manager may send the Forwarding Agent an Affinity containing explicit values for each of the fields. These Affinities are called Fixed Affinities. Typically Wildcard Affinities are used to instruct the Forwarding Agent to send packets received by the Forwarding Agent, which match the Wildcard Affinity, to the Service Manager. When the Service Manager receives the matching packet, the Service Manager typically will send the Forwarding Agent a Fixed Affinity. The Forwarding Agent uses Fixed Affinities to match packets coming from the network, execute any processing required on that packet, and forward that packet to a destination IP address (designated in the Fixed Affinity) called the Dispatch Address. When an IP packet arrives at the Forwarding Agent, the Forwarding Agent attempts to match the packet with the Fixed Affinities in the Fixed Affinity cache. If there is no match, an attempt is made to match the packet with the list of Wildcard Affinities. If there is no match the packet is routed normally. If there is a match with a Wildcard Affinity, the Forwarding Agent sends the packet to the Service Manager who will send the Forwarding Manager a Fixed Affinity which provides information on how to process IP packets similar to the one received by the Forwarding Agent. Processing of such packets may include sending the packet to the Service Manager. Such packets are called Interest Packets. Alternatively a Tickle Packet may be sent to the Service Manager which is an indication that a matched packet has been received by the Forwarding Agent. Reference: Cisco Appliance Services Architecture (CASA) document. _______________________________________ ( ) ( N E T W O R K ) (_______________________________________) | | | +---------------+ | | | |Service Manager|-+----------+--------------+ | +---------------+ | | | | | ++---------+ ++---------+ ++---------+ | F. Agent | | F. Agent | | F. Agent | +----------+ +----------+ +----------+ | | | ___|_________________|______________|__ ( ) ( N E T W O R K ) (_______________________________________)")


# Types definitions


# TEXTUAL-CONVENTIONS



class CasaFixedAffinityIndex(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16

    if mibBuilder.loadTexts:
        description = "This is a unique identifier for a Fixed Affinity."


# MIB Managed Objects in the order of their OIDs

_CiscoCasaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCasaMIBObjects = _CiscoCasaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1)
)
_CCasaGlobal_ObjectIdentity = ObjectIdentity
cCasaGlobal = _CCasaGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1)
)
_CCasaTable_Object = MibTable
cCasaTable = _CCasaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cCasaTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaTable.setDescription("Table of CASA configuration parameters.")
_CCasaEntry_Object = MibTableRow
cCasaEntry = _CCasaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1)
)
cCasaEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
)
if mibBuilder.loadTexts:
    cCasaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaEntry.setDescription("A list of administrative values for CASA.")


class _CCasaEntity_Type(Integer32):
    """Custom type cCasaEntity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("casaForwardingAgent", 1),
          ("casaGLoBalManager", 2),
          ("casaUnknownManager", 3))
    )


_CCasaEntity_Type.__name__ = "Integer32"
_CCasaEntity_Object = MibTableColumn
cCasaEntity = _CCasaEntity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 1),
    _CCasaEntity_Type()
)
cCasaEntity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaEntity.setStatus("current")
if mibBuilder.loadTexts:
    cCasaEntity.setDescription("This indicates the user of the CASA component. casaForwardingAgent: indicates that the objects in this row pertain to the Forwarding Agent. casaGLoBalManager : indicates that the objects in this row pertain to the GLoBal Manager. casaUnknownManager : indicates that the associated service manager is not currently emumerated.")


class _CCasaState_Type(Integer32):
    """Custom type cCasaState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("casaNotEnabled", 1),
          ("casaEnabled", 2),
          ("casaActive", 3))
    )


_CCasaState_Type.__name__ = "Integer32"
_CCasaState_Object = MibTableColumn
cCasaState = _CCasaState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 2),
    _CCasaState_Type()
)
cCasaState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaState.setStatus("current")
if mibBuilder.loadTexts:
    cCasaState.setDescription("casaNotEnabled: indicates that CASA is not configured. casaEnabled : indicates that CASA is configured. If the CASA entity is a Forwarding Agent, it is waiting for a Wildcard Affinity. casaActive : indicates that CASA is operational. i.e. For the Service Manager this state indicates that at least one Wildcard Affinity has been sent. For a Forwarding Agent this state indicates that Wildcard Affinity has been received and CASA is forwarding matching IP packets to the Service Manager. Setting cCasaState to casaNotEnabled will shut CASA down. Setting cCasaState to casaEnabled results in the following sequence of events: The configuration parameters cCasaCfgAddress, cCasaCfgMcastAddress are validated. If validated CASA is shut down if its not already, followed by CASA being enabled with the configuration parameters taking effect. If the configuration parameters are not valid then the set operation fails. Setting cCasaState to casaActive is invalid.")


class _CCasaStateNotificationEnabled_Type(TruthValue):
    """Custom type cCasaStateNotificationEnabled based on TruthValue"""
    defaultValue = 2


_CCasaStateNotificationEnabled_Type.__name__ = "TruthValue"
_CCasaStateNotificationEnabled_Object = MibTableColumn
cCasaStateNotificationEnabled = _CCasaStateNotificationEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 3),
    _CCasaStateNotificationEnabled_Type()
)
cCasaStateNotificationEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaStateNotificationEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cCasaStateNotificationEnabled.setDescription("true indicates that ciscoCasaStateChange notification is to be generated when the state changes. That is, the notification generation is enabled. false indicates that ciscoCasaStateChange notification generation is disabled.")
_CCasaCfgAddress_Type = IpAddress
_CCasaCfgAddress_Object = MibTableColumn
cCasaCfgAddress = _CCasaCfgAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 4),
    _CCasaCfgAddress_Type()
)
cCasaCfgAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaCfgAddress.setStatus("current")
if mibBuilder.loadTexts:
    cCasaCfgAddress.setDescription("The configured IP address of the CASA feature. This IP address is unique per box participating in CASA. This takes effect in the running system when cCasaState is set to casaEnabled, at which time this object is copied to cCasaAddress.")
_CCasaCfgAddressMask_Type = IpAddress
_CCasaCfgAddressMask_Object = MibTableColumn
cCasaCfgAddressMask = _CCasaCfgAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 5),
    _CCasaCfgAddressMask_Type()
)
cCasaCfgAddressMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaCfgAddressMask.setStatus("obsolete")
if mibBuilder.loadTexts:
    cCasaCfgAddressMask.setDescription("The configured IP subnet mask of the CASA feature. This takes effect in the running system when cCasaState is set to casaEnabled, at which time this object is copied to cCasaAddressMask.")
_CCasaCfgMcastAddress_Type = IpAddress
_CCasaCfgMcastAddress_Object = MibTableColumn
cCasaCfgMcastAddress = _CCasaCfgMcastAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 6),
    _CCasaCfgMcastAddress_Type()
)
cCasaCfgMcastAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaCfgMcastAddress.setStatus("current")
if mibBuilder.loadTexts:
    cCasaCfgMcastAddress.setDescription("The multicast IP address for this CASA Entity. This is used to listen for Wildcard Affinities in the case of a Forwarding Agent, or for sending Wildcard Affinities in the case of a Service Manager. This takes effect in the running system when cCasaState is set to casaEnabled, at which time this object is copied to cCasaMcastAddress.")
_CCasaAddress_Type = IpAddress
_CCasaAddress_Object = MibTableColumn
cCasaAddress = _CCasaAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 7),
    _CCasaAddress_Type()
)
cCasaAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAddress.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAddress.setDescription("The operational IP address of the CASA Entity. When cCasaState is set to casaEnabled, this object attains the value contained in cCasaCfgAddress. A get on this object when cCasaState is casaNotEnabled returns a noSuchObject exception.")
_CCasaAddressMask_Type = IpAddress
_CCasaAddressMask_Object = MibTableColumn
cCasaAddressMask = _CCasaAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 8),
    _CCasaAddressMask_Type()
)
cCasaAddressMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAddressMask.setStatus("obsolete")
if mibBuilder.loadTexts:
    cCasaAddressMask.setDescription("The operational IP subnet mask of the CASA feature. When cCasaState is set to casaEnabled, this object attains the value contained in cCasaCfgAddressMask. A get on this object when cCasaState is casaNotEnabled returns a noSuchObject exception.")
_CCasaMcastAddress_Type = IpAddress
_CCasaMcastAddress_Object = MibTableColumn
cCasaMcastAddress = _CCasaMcastAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 1, 1, 1, 9),
    _CCasaMcastAddress_Type()
)
cCasaMcastAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaMcastAddress.setStatus("current")
if mibBuilder.loadTexts:
    cCasaMcastAddress.setDescription("The operational multicast IP address for this CASA Entity. This is used to listen for Wildcard Affinities in the case of a Forwarding Agent, or for sending Wildcard Affinities in the case of a Service Manager. When cCasaState is set to casaEnabled, this object attains the value contained in cCasaCfgMcastAddress. A get on this object when cCasaState is casaNotEnabled returns a noSuchObject exception.")
_CCasaStats_ObjectIdentity = ObjectIdentity
cCasaStats = _CCasaStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2)
)
_CCasaAffinityCacheStatsTable_Object = MibTable
cCasaAffinityCacheStatsTable = _CCasaAffinityCacheStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheStatsTable.setDescription("Table of Fixed Affinity cache statistics. The CASA Entity maintains a cache of Fixed Affinities. This table contains objects that detail the dynamics of the cache.")
_CCasaAffinityCacheStatsEntry_Object = MibTableRow
cCasaAffinityCacheStatsEntry = _CCasaAffinityCacheStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1)
)
cCasaAffinityCacheStatsEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheStatsEntry.setDescription("A list of Fixed Affinity cache statistics objects.")
_CCasaAffinityCacheNumOf_Type = Gauge32
_CCasaAffinityCacheNumOf_Object = MibTableColumn
cCasaAffinityCacheNumOf = _CCasaAffinityCacheNumOf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 1),
    _CCasaAffinityCacheNumOf_Type()
)
cCasaAffinityCacheNumOf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNumOf.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNumOf.setUnits("affinities")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNumOf.setDescription("This is the number of affinities in the affinity cache. This is the number of entries in each of the following tables: cCasaAffinityCacheSrcTable, cCasaAffinityCacheDestTable, cCasaAffinityCacheDispatchTable")
_CCasaAffinityCacheHiWtrMrk_Type = Unsigned32
_CCasaAffinityCacheHiWtrMrk_Object = MibTableColumn
cCasaAffinityCacheHiWtrMrk = _CCasaAffinityCacheHiWtrMrk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 2),
    _CCasaAffinityCacheHiWtrMrk_Type()
)
cCasaAffinityCacheHiWtrMrk.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHiWtrMrk.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHiWtrMrk.setUnits("affinities")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHiWtrMrk.setDescription("This is the maximum number of affinities (high water mark) concurrently held in the affinity cache since last time cCasaState transitioned to cCasaEnabled or since cCasaAffinityCacheHiWtrMrk was reset. Resetting this object is achieved via setting this object to 0. Attempting to set this object to any other value will result in a wrongValue error.")
_CCasaAffinityCacheHiWtrMrkReset_Type = TimeStamp
_CCasaAffinityCacheHiWtrMrkReset_Object = MibTableColumn
cCasaAffinityCacheHiWtrMrkReset = _CCasaAffinityCacheHiWtrMrkReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 3),
    _CCasaAffinityCacheHiWtrMrkReset_Type()
)
cCasaAffinityCacheHiWtrMrkReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHiWtrMrkReset.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHiWtrMrkReset.setDescription("This indicates when cCasaAffinityCacheHiWtrMrk was set to 0.")
_CCasaAffinityCacheNoStorageDrops_Type = Counter32
_CCasaAffinityCacheNoStorageDrops_Object = MibTableColumn
cCasaAffinityCacheNoStorageDrops = _CCasaAffinityCacheNoStorageDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 4),
    _CCasaAffinityCacheNoStorageDrops_Type()
)
cCasaAffinityCacheNoStorageDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNoStorageDrops.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNoStorageDrops.setUnits("affinities")
if mibBuilder.loadTexts:
    cCasaAffinityCacheNoStorageDrops.setDescription("Count of affinities which we were unable to enter in the affinity cache due to low memory conditions.")
_CCasaAffinityCacheHits_Type = Counter32
_CCasaAffinityCacheHits_Object = MibTableColumn
cCasaAffinityCacheHits = _CCasaAffinityCacheHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 5),
    _CCasaAffinityCacheHits_Type()
)
cCasaAffinityCacheHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHits.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHits.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHits.setDescription("Number of packets which matched a Fixed Affinity stored in this Forwarding Agent Fixed Affinity cache.")
_CCasaAffinityCacheHCHits_Type = Counter64
_CCasaAffinityCacheHCHits_Object = MibTableColumn
cCasaAffinityCacheHCHits = _CCasaAffinityCacheHCHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 6),
    _CCasaAffinityCacheHCHits_Type()
)
cCasaAffinityCacheHCHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCHits.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCHits.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCHits.setDescription("Number of packets which matched a Fixed Affinity stored in this Forwarding Agent fixed affinity cache. This object is a 64-bit version of cCasaHits.")
_CCasaAffinityCacheMisses_Type = Counter32
_CCasaAffinityCacheMisses_Object = MibTableColumn
cCasaAffinityCacheMisses = _CCasaAffinityCacheMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 7),
    _CCasaAffinityCacheMisses_Type()
)
cCasaAffinityCacheMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheMisses.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheMisses.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaAffinityCacheMisses.setDescription("Number of packets which did not match a Fixed Affinity stored in this Forwarding Agent fixed affinity cache.")
_CCasaAffinityCacheHCMisses_Type = Counter64
_CCasaAffinityCacheHCMisses_Object = MibTableColumn
cCasaAffinityCacheHCMisses = _CCasaAffinityCacheHCMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 8),
    _CCasaAffinityCacheHCMisses_Type()
)
cCasaAffinityCacheHCMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCMisses.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCMisses.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaAffinityCacheHCMisses.setDescription("Number of packets which did not match a Fixed Affinity stored in this Forwarding Agent fixed affinity cache. This object is a 64-bit version of cCasaAffinityMisses.")
_CCasaAffinityCacheIntrTimeouts_Type = Counter32
_CCasaAffinityCacheIntrTimeouts_Object = MibTableColumn
cCasaAffinityCacheIntrTimeouts = _CCasaAffinityCacheIntrTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 1, 1, 9),
    _CCasaAffinityCacheIntrTimeouts_Type()
)
cCasaAffinityCacheIntrTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheIntrTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheIntrTimeouts.setUnits("affinities")
if mibBuilder.loadTexts:
    cCasaAffinityCacheIntrTimeouts.setDescription("Number of expected Fixed Affinities that were not received from the Service Manager for this Wildcard Affinity within a period of time from when a Fixed Affinity was requested by this Forwarding Agent.")
_CCasaStatsTable_Object = MibTable
cCasaStatsTable = _CCasaStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cCasaStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaStatsTable.setDescription("Table of CASA statistics.")
_CCasaStatsEntry_Object = MibTableRow
cCasaStatsEntry = _CCasaStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 2, 1)
)
cCasaStatsEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
)
if mibBuilder.loadTexts:
    cCasaStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaStatsEntry.setDescription("A list of Fixed Affinity cache statistics objects.")
_CCasaInterestPackets_Type = Counter32
_CCasaInterestPackets_Object = MibTableColumn
cCasaInterestPackets = _CCasaInterestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 2, 1, 1),
    _CCasaInterestPackets_Type()
)
cCasaInterestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaInterestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cCasaInterestPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaInterestPackets.setDescription("Number of Interest Packets send to the Service Manager by this Forwarding Agent or the number of Interest Packets received by this Service Manager.")
_CCasaInterestTickles_Type = Counter32
_CCasaInterestTickles_Object = MibTableColumn
cCasaInterestTickles = _CCasaInterestTickles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 2, 2, 1, 2),
    _CCasaInterestTickles_Type()
)
cCasaInterestTickles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaInterestTickles.setStatus("current")
if mibBuilder.loadTexts:
    cCasaInterestTickles.setUnits("packets")
if mibBuilder.loadTexts:
    cCasaInterestTickles.setDescription("Number of Tickle packets sent to the Service Manager by this Forwarding Agent or the number of Tickle Packets received by this Service Manager.")
_CCasaAdmin_ObjectIdentity = ObjectIdentity
cCasaAdmin = _CCasaAdmin_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3)
)
_CCasaAdminTable_Object = MibTable
cCasaAdminTable = _CCasaAdminTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cCasaAdminTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminTable.setDescription("Table of Multicast ports used by the Casa Entity to listen for Wildcard Affinities in the case of a Forwarding Agent, or for sending Wildcard Affinities in the case of a Service Manager. Adding entries to this table allows Forwarding Agents and Service Managers to exchange Wildcard Affinities on that multicast port. In this way, groups of Forwarding Agents may be configured to participate with particular groups of Service Managers.")
_CCasaAdminEntry_Object = MibTableRow
cCasaAdminEntry = _CCasaAdminEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1)
)
cCasaAdminEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
    (0, "CISCO-CASA-MIB", "cCasaAdminMcastPort"),
)
if mibBuilder.loadTexts:
    cCasaAdminEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminEntry.setDescription("A list of administrative values for the CASA Entity. Rows in this table are created via cCasaAdminRowStatus in accordance with the RowStatus convention, and via the command line interface.")
_CCasaAdminMcastPort_Type = CiscoPort
_CCasaAdminMcastPort_Object = MibTableColumn
cCasaAdminMcastPort = _CCasaAdminMcastPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1, 1),
    _CCasaAdminMcastPort_Type()
)
cCasaAdminMcastPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAdminMcastPort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminMcastPort.setDescription("Multicast port which this CASA Entity uses to exchange Wildcard Affinities with its CASA Partner.")


class _CCasaAdminMcastPasswd_Type(DisplayString):
    """Custom type cCasaAdminMcastPasswd based on DisplayString"""
    defaultHexValue = ""

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CCasaAdminMcastPasswd_Type.__name__ = "DisplayString"
_CCasaAdminMcastPasswd_Object = MibTableColumn
cCasaAdminMcastPasswd = _CCasaAdminMcastPasswd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1, 2),
    _CCasaAdminMcastPasswd_Type()
)
cCasaAdminMcastPasswd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswd.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswd.setDescription("Multicast password corresponding to this Multicast port. This is used to authenticate all control flows between this CASA Entity and its CASA Partner. Issuing a set on this object with a zero length string indicates that the password is not in effect. For security purposes, a get on this returns a zero length string.")


class _CCasaAdminMcastPasswdTimeout_Type(Unsigned32):
    """Custom type cCasaAdminMcastPasswdTimeout based on Unsigned32"""
    defaultValue = 12

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CCasaAdminMcastPasswdTimeout_Type.__name__ = "Unsigned32"
_CCasaAdminMcastPasswdTimeout_Object = MibTableColumn
cCasaAdminMcastPasswdTimeout = _CCasaAdminMcastPasswdTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1, 3),
    _CCasaAdminMcastPasswdTimeout_Type()
)
cCasaAdminMcastPasswdTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdTimeout.setDescription("Number of seconds that the previous password stays in effect after receiving the new password. This is to allow all CASA components time to synchronize with the new password.")
_CCasaAdminMcastPasswdFailures_Type = Counter32
_CCasaAdminMcastPasswdFailures_Object = MibTableColumn
cCasaAdminMcastPasswdFailures = _CCasaAdminMcastPasswdFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1, 4),
    _CCasaAdminMcastPasswdFailures_Type()
)
cCasaAdminMcastPasswdFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdFailures.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cCasaAdminMcastPasswdFailures.setDescription("Count of multicast password authentication failures.")
_CCasaAdminRowStatus_Type = RowStatus
_CCasaAdminRowStatus_Object = MibTableColumn
cCasaAdminRowStatus = _CCasaAdminRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 3, 1, 1, 5),
    _CCasaAdminRowStatus_Type()
)
cCasaAdminRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cCasaAdminRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAdminRowStatus.setDescription("This object is used by a management station to create or delete the row entry in cCasaAdminTable following the RowStatus textual convention.")
_CCasaAffinityCache_ObjectIdentity = ObjectIdentity
cCasaAffinityCache = _CCasaAffinityCache_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4)
)
_CCasaAffinityCacheSrcTable_Object = MibTable
cCasaAffinityCacheSrcTable = _CCasaAffinityCacheSrcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcTable.setDescription("Table of Fixed Affinity cache entries. The number of entries for the specific Casa Entity is given by cCasaAffinityCacheNumOf.")
_CCasaAffinityCacheSrcEntry_Object = MibTableRow
cCasaAffinityCacheSrcEntry = _CCasaAffinityCacheSrcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1)
)
cCasaAffinityCacheSrcEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheSrcSourceAddr"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheSrcIndex"),
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcEntry.setDescription("A list of Fixed Affinity cache objects with indices ordered to allow access by source IP address. Entries are added to this table dynamically by the subagent when Fixed Affinities are sent or received by the Casa Entity. Entries are deleted via a timeout associated with the Fixed Affinity.")
_CCasaAffinityCacheSrcSourceAddr_Type = IpAddress
_CCasaAffinityCacheSrcSourceAddr_Object = MibTableColumn
cCasaAffinityCacheSrcSourceAddr = _CCasaAffinityCacheSrcSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 1),
    _CCasaAffinityCacheSrcSourceAddr_Type()
)
cCasaAffinityCacheSrcSourceAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcSourceAddr.setDescription("The value used to compare the source IP address of TCP and UDP packets.")
_CCasaAffinityCacheSrcIndex_Type = CasaFixedAffinityIndex
_CCasaAffinityCacheSrcIndex_Object = MibTableColumn
cCasaAffinityCacheSrcIndex = _CCasaAffinityCacheSrcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 2),
    _CCasaAffinityCacheSrcIndex_Type()
)
cCasaAffinityCacheSrcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcIndex.setDescription("The value of this index uniquely identifies entries in the table for the Casa Entity. This index is a constructed by concatenating values of SourceAddr, SourcePort, DestinationAddr, DestinationPort, and SrcProtocol. However the order is implementation specific to optimize processing of the powerful get next snmp operation.")
_CCasaAffinityCacheSrcSourcePort_Type = CiscoPort
_CCasaAffinityCacheSrcSourcePort_Object = MibTableColumn
cCasaAffinityCacheSrcSourcePort = _CCasaAffinityCacheSrcSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 3),
    _CCasaAffinityCacheSrcSourcePort_Type()
)
cCasaAffinityCacheSrcSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcSourcePort.setDescription("The value used to compare the source port of the TCP and UDP packets.")
_CCasaAffinityCacheSrcDestAddr_Type = IpAddress
_CCasaAffinityCacheSrcDestAddr_Object = MibTableColumn
cCasaAffinityCacheSrcDestAddr = _CCasaAffinityCacheSrcDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 4),
    _CCasaAffinityCacheSrcDestAddr_Type()
)
cCasaAffinityCacheSrcDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDestAddr.setDescription("The value used to compare the destination IP address of the TCP and UDP packets.")
_CCasaAffinityCacheSrcDestPort_Type = CiscoPort
_CCasaAffinityCacheSrcDestPort_Object = MibTableColumn
cCasaAffinityCacheSrcDestPort = _CCasaAffinityCacheSrcDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 5),
    _CCasaAffinityCacheSrcDestPort_Type()
)
cCasaAffinityCacheSrcDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDestPort.setDescription("The value used to compare the destination port of the TCP and UDP packets.")
_CCasaAffinityCacheSrcProtocol_Type = CiscoIpProtocol
_CCasaAffinityCacheSrcProtocol_Object = MibTableColumn
cCasaAffinityCacheSrcProtocol = _CCasaAffinityCacheSrcProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 6),
    _CCasaAffinityCacheSrcProtocol_Type()
)
cCasaAffinityCacheSrcProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcProtocol.setDescription("The value used to compare the IP Protocol field of the TCP and UDP packets.")
_CCasaAffinityCacheSrcDispAddr_Type = IpAddress
_CCasaAffinityCacheSrcDispAddr_Object = MibTableColumn
cCasaAffinityCacheSrcDispAddr = _CCasaAffinityCacheSrcDispAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 1, 1, 7),
    _CCasaAffinityCacheSrcDispAddr_Type()
)
cCasaAffinityCacheSrcDispAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDispAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheSrcDispAddr.setDescription("IP address to which this Casa Entity will forward packets which match this Affinity.")
_CCasaAffinityCacheDestTable_Object = MibTable
cCasaAffinityCacheDestTable = _CCasaAffinityCacheDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestTable.setDescription("Table of Fixed Affinity cache entries. The number of entries for the specific Casa Entity is given by cCasaAffinityCacheNumOf. This table contains the same entries as cCasaAffinityCacheSrcTable. The order of the entries are in accordance with the described indices.")
_CCasaAffinityCacheDestEntry_Object = MibTableRow
cCasaAffinityCacheDestEntry = _CCasaAffinityCacheDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1)
)
cCasaAffinityCacheDestEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheDestDestAddr"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheDestIndex"),
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestEntry.setDescription("A list of Fixed Affinity cache objects with indices ordered to allow access by destination IP address. Entries are added to this table dynamically by the subagent when Fixed Affinities are sent or received by the Casa Entity. Entries are deleted via a timeout associated with the Fixed Affinity.")
_CCasaAffinityCacheDestDestAddr_Type = IpAddress
_CCasaAffinityCacheDestDestAddr_Object = MibTableColumn
cCasaAffinityCacheDestDestAddr = _CCasaAffinityCacheDestDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 1),
    _CCasaAffinityCacheDestDestAddr_Type()
)
cCasaAffinityCacheDestDestAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDestAddr.setDescription("The value used to compare the destination IP address of the TCP and UDP packets.")
_CCasaAffinityCacheDestIndex_Type = CasaFixedAffinityIndex
_CCasaAffinityCacheDestIndex_Object = MibTableColumn
cCasaAffinityCacheDestIndex = _CCasaAffinityCacheDestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 2),
    _CCasaAffinityCacheDestIndex_Type()
)
cCasaAffinityCacheDestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestIndex.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestIndex.setDescription("The value of this index uniquely identifies entries in the table for the Casa Entity. This index is a constructed by concatenating values of SourceAddr, SourcePort, DestinationAddr, DestinationPort, and SrcProtocol. However the order is implementation specific to optimize processing of the powerful get next snmp operation.")
_CCasaAffinityCacheDestDestPort_Type = CiscoPort
_CCasaAffinityCacheDestDestPort_Object = MibTableColumn
cCasaAffinityCacheDestDestPort = _CCasaAffinityCacheDestDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 3),
    _CCasaAffinityCacheDestDestPort_Type()
)
cCasaAffinityCacheDestDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDestPort.setDescription("The value used to compare the destination port of the TCP and UDP packets.")
_CCasaAffinityCacheDestSourceAddr_Type = IpAddress
_CCasaAffinityCacheDestSourceAddr_Object = MibTableColumn
cCasaAffinityCacheDestSourceAddr = _CCasaAffinityCacheDestSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 4),
    _CCasaAffinityCacheDestSourceAddr_Type()
)
cCasaAffinityCacheDestSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestSourceAddr.setDescription("The value used to compare the source IP address of TCP and UDP packets.")
_CCasaAffinityCacheDestSourcePort_Type = CiscoPort
_CCasaAffinityCacheDestSourcePort_Object = MibTableColumn
cCasaAffinityCacheDestSourcePort = _CCasaAffinityCacheDestSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 5),
    _CCasaAffinityCacheDestSourcePort_Type()
)
cCasaAffinityCacheDestSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestSourcePort.setDescription("The value used to compare the source port of the TCP and UDP packets.")
_CCasaAffinityCacheDestProtocol_Type = CiscoIpProtocol
_CCasaAffinityCacheDestProtocol_Object = MibTableColumn
cCasaAffinityCacheDestProtocol = _CCasaAffinityCacheDestProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 6),
    _CCasaAffinityCacheDestProtocol_Type()
)
cCasaAffinityCacheDestProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestProtocol.setDescription("The value used to compare the IP Protocol field of the TCP and UDP packets.")
_CCasaAffinityCacheDestDispAddr_Type = IpAddress
_CCasaAffinityCacheDestDispAddr_Object = MibTableColumn
cCasaAffinityCacheDestDispAddr = _CCasaAffinityCacheDestDispAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 2, 1, 7),
    _CCasaAffinityCacheDestDispAddr_Type()
)
cCasaAffinityCacheDestDispAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDispAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDestDispAddr.setDescription("IP address to which this Casa Entity will forward packets which match this Affinity.")
_CCasaAffinityCacheDispatchTable_Object = MibTable
cCasaAffinityCacheDispatchTable = _CCasaAffinityCacheDispatchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchTable.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchTable.setDescription("Table of Fixed Affinity cache entries. The number of entries for the specific Casa Entity is given by cCasaAffinityCacheNumOf. This table contains the same entries as cCasaAffinityCacheSrcTable. The order of the entries are in accordance with the described indices.")
_CCasaAffinityCacheDispatchEntry_Object = MibTableRow
cCasaAffinityCacheDispatchEntry = _CCasaAffinityCacheDispatchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1)
)
cCasaAffinityCacheDispatchEntry.setIndexNames(
    (0, "CISCO-CASA-MIB", "cCasaEntity"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheDispDispAddr"),
    (0, "CISCO-CASA-MIB", "cCasaAffinityCacheDispatchIndex"),
)
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchEntry.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchEntry.setDescription("A list of Fixed Affinity cache objects with indices ordered to allow access by the dispatch IP address. Entries are added to this table dynamically by the subagent when Fixed Affinities are sent or received by the Casa Entity. Entries are deleted via a timeout associated with the Fixed Affinity.")
_CCasaAffinityCacheDispDispAddr_Type = IpAddress
_CCasaAffinityCacheDispDispAddr_Object = MibTableColumn
cCasaAffinityCacheDispDispAddr = _CCasaAffinityCacheDispDispAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 1),
    _CCasaAffinityCacheDispDispAddr_Type()
)
cCasaAffinityCacheDispDispAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDispAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDispAddr.setDescription("IP address to which this Casa Entity will forward packets which match this Affinity.")
_CCasaAffinityCacheDispatchIndex_Type = CasaFixedAffinityIndex
_CCasaAffinityCacheDispatchIndex_Object = MibTableColumn
cCasaAffinityCacheDispatchIndex = _CCasaAffinityCacheDispatchIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 2),
    _CCasaAffinityCacheDispatchIndex_Type()
)
cCasaAffinityCacheDispatchIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchIndex.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispatchIndex.setDescription("The value of this index uniquely identifies entries in the table for the Casa Entity. This index is a constructed by concatenating values of SourceAddr, SourcePort, DestinationAddr, DestinationPort, and SrcProtocol. However the order is implementation specific to optimize processing of the powerful get next snmp operation.")
_CCasaAffinityCacheDispDestAddr_Type = IpAddress
_CCasaAffinityCacheDispDestAddr_Object = MibTableColumn
cCasaAffinityCacheDispDestAddr = _CCasaAffinityCacheDispDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 3),
    _CCasaAffinityCacheDispDestAddr_Type()
)
cCasaAffinityCacheDispDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDestAddr.setDescription("The value used to compare the destination IP address of the TCP and UDP packets.")
_CCasaAffinityCacheDispDestPort_Type = CiscoPort
_CCasaAffinityCacheDispDestPort_Object = MibTableColumn
cCasaAffinityCacheDispDestPort = _CCasaAffinityCacheDispDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 4),
    _CCasaAffinityCacheDispDestPort_Type()
)
cCasaAffinityCacheDispDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispDestPort.setDescription("The value used to compare the destination port of the TCP and UDP packets.")
_CCasaAffinityCacheDispSourceAddr_Type = IpAddress
_CCasaAffinityCacheDispSourceAddr_Object = MibTableColumn
cCasaAffinityCacheDispSourceAddr = _CCasaAffinityCacheDispSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 5),
    _CCasaAffinityCacheDispSourceAddr_Type()
)
cCasaAffinityCacheDispSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispSourceAddr.setDescription("The value used to compare the source IP address of TCP and UDP packets.")
_CCasaAffinityCacheDispSourcePort_Type = CiscoPort
_CCasaAffinityCacheDispSourcePort_Object = MibTableColumn
cCasaAffinityCacheDispSourcePort = _CCasaAffinityCacheDispSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 6),
    _CCasaAffinityCacheDispSourcePort_Type()
)
cCasaAffinityCacheDispSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispSourcePort.setDescription("The value used to compare the source port of the TCP and UDP packets.")
_CCasaAffinityCacheDispProtocol_Type = CiscoIpProtocol
_CCasaAffinityCacheDispProtocol_Object = MibTableColumn
cCasaAffinityCacheDispProtocol = _CCasaAffinityCacheDispProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 1, 4, 3, 1, 7),
    _CCasaAffinityCacheDispProtocol_Type()
)
cCasaAffinityCacheDispProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cCasaAffinityCacheDispProtocol.setDescription("The value used to compare the IP Protocol field of the TCP and UDP packets.")
_CiscoCasaMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoCasaMIBNotificationPrefix = _CiscoCasaMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 2)
)
_CiscoCasaMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoCasaMIBNotifications = _CiscoCasaMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 2, 0)
)
_CiscoCasaMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCasaMIBConformance = _CiscoCasaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3)
)
_CiscoCasaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCasaMIBCompliances = _CiscoCasaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 1)
)
_CiscoCasaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCasaMIBGroups = _CiscoCasaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2)
)

# Managed Objects groups

ciscoCasaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 1)
)
ciscoCasaGroup.setObjects(
      *(("CISCO-CASA-MIB", "cCasaState"),
        ("CISCO-CASA-MIB", "cCasaStateNotificationEnabled"),
        ("CISCO-CASA-MIB", "cCasaCfgAddress"),
        ("CISCO-CASA-MIB", "cCasaCfgMcastAddress"),
        ("CISCO-CASA-MIB", "cCasaAddress"),
        ("CISCO-CASA-MIB", "cCasaMcastAddress"))
)
if mibBuilder.loadTexts:
    ciscoCasaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaGroup.setDescription("CASA global objects.")

ciscoCasaAdminGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 2)
)
ciscoCasaAdminGroup.setObjects(
      *(("CISCO-CASA-MIB", "cCasaAdminMcastPasswd"),
        ("CISCO-CASA-MIB", "cCasaAdminMcastPasswdTimeout"),
        ("CISCO-CASA-MIB", "cCasaAdminMcastPasswdFailures"),
        ("CISCO-CASA-MIB", "cCasaAdminRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoCasaAdminGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaAdminGroup.setDescription("CASA configuration objects.")

ciscoCasaAffinityCacheGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 3)
)
ciscoCasaAffinityCacheGroup.setObjects(
      *(("CISCO-CASA-MIB", "cCasaAffinityCacheNumOf"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheHiWtrMrk"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheHiWtrMrkReset"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheNoStorageDrops"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheHits"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheHCHits"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheMisses"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheHCMisses"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheIntrTimeouts"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheSrcSourcePort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheSrcDestAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheSrcDestPort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheSrcProtocol"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheSrcDispAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDestDestPort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDestSourceAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDestSourcePort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDestProtocol"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDestDispAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDispDestAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDispDestPort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDispSourceAddr"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDispSourcePort"),
        ("CISCO-CASA-MIB", "cCasaAffinityCacheDispProtocol"))
)
if mibBuilder.loadTexts:
    ciscoCasaAffinityCacheGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaAffinityCacheGroup.setDescription("CASA affinity cache objects.")

ciscoCasaStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 4)
)
ciscoCasaStatsGroup.setObjects(
      *(("CISCO-CASA-MIB", "cCasaInterestPackets"),
        ("CISCO-CASA-MIB", "cCasaInterestTickles"))
)
if mibBuilder.loadTexts:
    ciscoCasaStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCasaStatsGroup.setDescription("CASA statistics objects.")

ciscoCasaObsoleteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 5)
)
ciscoCasaObsoleteGroup.setObjects(
      *(("CISCO-CASA-MIB", "cCasaCfgAddressMask"),
        ("CISCO-CASA-MIB", "cCasaAddressMask"))
)
if mibBuilder.loadTexts:
    ciscoCasaObsoleteGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCasaObsoleteGroup.setDescription("CASA obsolete objects.")


# Notification objects

ciscoCasaStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 2, 1)
)
ciscoCasaStateChange.setObjects(
    ("CISCO-CASA-MIB", "cCasaState")
)
if mibBuilder.loadTexts:
    ciscoCasaStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaStateChange.setDescription("This notification indicates that the cCasaState object has changed value. Issued when CASA is configured or removed on the CASA Entity. This is gated on cCasaStateNotificationEnabled.")


# Notifications groups

ciscoCasaNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 2, 6)
)
ciscoCasaNotifGroup.setObjects(
    ("CISCO-CASA-MIB", "ciscoCasaStateChange")
)
if mibBuilder.loadTexts:
    ciscoCasaNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaNotifGroup.setDescription("A collection of objects providing CASA notifications.")


# Agent capabilities


# Module compliance

ciscoCasaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 122, 3, 1, 1)
)
ciscoCasaMIBCompliance.setObjects(
      *(("CISCO-CASA-MIB", "ciscoCasaGroup"),
        ("CISCO-CASA-MIB", "ciscoCasaAdminGroup"),
        ("CISCO-CASA-MIB", "ciscoCasaAffinityCacheGroup"),
        ("CISCO-CASA-MIB", "ciscoCasaStatsGroup"),
        ("CISCO-CASA-MIB", "ciscoCasaNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCasaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCasaMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CASA MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CASA-MIB",
    **{"CasaFixedAffinityIndex": CasaFixedAffinityIndex,
       "ciscoCasaMIB": ciscoCasaMIB,
       "ciscoCasaMIBObjects": ciscoCasaMIBObjects,
       "cCasaGlobal": cCasaGlobal,
       "cCasaTable": cCasaTable,
       "cCasaEntry": cCasaEntry,
       "cCasaEntity": cCasaEntity,
       "cCasaState": cCasaState,
       "cCasaStateNotificationEnabled": cCasaStateNotificationEnabled,
       "cCasaCfgAddress": cCasaCfgAddress,
       "cCasaCfgAddressMask": cCasaCfgAddressMask,
       "cCasaCfgMcastAddress": cCasaCfgMcastAddress,
       "cCasaAddress": cCasaAddress,
       "cCasaAddressMask": cCasaAddressMask,
       "cCasaMcastAddress": cCasaMcastAddress,
       "cCasaStats": cCasaStats,
       "cCasaAffinityCacheStatsTable": cCasaAffinityCacheStatsTable,
       "cCasaAffinityCacheStatsEntry": cCasaAffinityCacheStatsEntry,
       "cCasaAffinityCacheNumOf": cCasaAffinityCacheNumOf,
       "cCasaAffinityCacheHiWtrMrk": cCasaAffinityCacheHiWtrMrk,
       "cCasaAffinityCacheHiWtrMrkReset": cCasaAffinityCacheHiWtrMrkReset,
       "cCasaAffinityCacheNoStorageDrops": cCasaAffinityCacheNoStorageDrops,
       "cCasaAffinityCacheHits": cCasaAffinityCacheHits,
       "cCasaAffinityCacheHCHits": cCasaAffinityCacheHCHits,
       "cCasaAffinityCacheMisses": cCasaAffinityCacheMisses,
       "cCasaAffinityCacheHCMisses": cCasaAffinityCacheHCMisses,
       "cCasaAffinityCacheIntrTimeouts": cCasaAffinityCacheIntrTimeouts,
       "cCasaStatsTable": cCasaStatsTable,
       "cCasaStatsEntry": cCasaStatsEntry,
       "cCasaInterestPackets": cCasaInterestPackets,
       "cCasaInterestTickles": cCasaInterestTickles,
       "cCasaAdmin": cCasaAdmin,
       "cCasaAdminTable": cCasaAdminTable,
       "cCasaAdminEntry": cCasaAdminEntry,
       "cCasaAdminMcastPort": cCasaAdminMcastPort,
       "cCasaAdminMcastPasswd": cCasaAdminMcastPasswd,
       "cCasaAdminMcastPasswdTimeout": cCasaAdminMcastPasswdTimeout,
       "cCasaAdminMcastPasswdFailures": cCasaAdminMcastPasswdFailures,
       "cCasaAdminRowStatus": cCasaAdminRowStatus,
       "cCasaAffinityCache": cCasaAffinityCache,
       "cCasaAffinityCacheSrcTable": cCasaAffinityCacheSrcTable,
       "cCasaAffinityCacheSrcEntry": cCasaAffinityCacheSrcEntry,
       "cCasaAffinityCacheSrcSourceAddr": cCasaAffinityCacheSrcSourceAddr,
       "cCasaAffinityCacheSrcIndex": cCasaAffinityCacheSrcIndex,
       "cCasaAffinityCacheSrcSourcePort": cCasaAffinityCacheSrcSourcePort,
       "cCasaAffinityCacheSrcDestAddr": cCasaAffinityCacheSrcDestAddr,
       "cCasaAffinityCacheSrcDestPort": cCasaAffinityCacheSrcDestPort,
       "cCasaAffinityCacheSrcProtocol": cCasaAffinityCacheSrcProtocol,
       "cCasaAffinityCacheSrcDispAddr": cCasaAffinityCacheSrcDispAddr,
       "cCasaAffinityCacheDestTable": cCasaAffinityCacheDestTable,
       "cCasaAffinityCacheDestEntry": cCasaAffinityCacheDestEntry,
       "cCasaAffinityCacheDestDestAddr": cCasaAffinityCacheDestDestAddr,
       "cCasaAffinityCacheDestIndex": cCasaAffinityCacheDestIndex,
       "cCasaAffinityCacheDestDestPort": cCasaAffinityCacheDestDestPort,
       "cCasaAffinityCacheDestSourceAddr": cCasaAffinityCacheDestSourceAddr,
       "cCasaAffinityCacheDestSourcePort": cCasaAffinityCacheDestSourcePort,
       "cCasaAffinityCacheDestProtocol": cCasaAffinityCacheDestProtocol,
       "cCasaAffinityCacheDestDispAddr": cCasaAffinityCacheDestDispAddr,
       "cCasaAffinityCacheDispatchTable": cCasaAffinityCacheDispatchTable,
       "cCasaAffinityCacheDispatchEntry": cCasaAffinityCacheDispatchEntry,
       "cCasaAffinityCacheDispDispAddr": cCasaAffinityCacheDispDispAddr,
       "cCasaAffinityCacheDispatchIndex": cCasaAffinityCacheDispatchIndex,
       "cCasaAffinityCacheDispDestAddr": cCasaAffinityCacheDispDestAddr,
       "cCasaAffinityCacheDispDestPort": cCasaAffinityCacheDispDestPort,
       "cCasaAffinityCacheDispSourceAddr": cCasaAffinityCacheDispSourceAddr,
       "cCasaAffinityCacheDispSourcePort": cCasaAffinityCacheDispSourcePort,
       "cCasaAffinityCacheDispProtocol": cCasaAffinityCacheDispProtocol,
       "ciscoCasaMIBNotificationPrefix": ciscoCasaMIBNotificationPrefix,
       "ciscoCasaMIBNotifications": ciscoCasaMIBNotifications,
       "ciscoCasaStateChange": ciscoCasaStateChange,
       "ciscoCasaMIBConformance": ciscoCasaMIBConformance,
       "ciscoCasaMIBCompliances": ciscoCasaMIBCompliances,
       "ciscoCasaMIBCompliance": ciscoCasaMIBCompliance,
       "ciscoCasaMIBGroups": ciscoCasaMIBGroups,
       "ciscoCasaGroup": ciscoCasaGroup,
       "ciscoCasaAdminGroup": ciscoCasaAdminGroup,
       "ciscoCasaAffinityCacheGroup": ciscoCasaAffinityCacheGroup,
       "ciscoCasaStatsGroup": ciscoCasaStatsGroup,
       "ciscoCasaObsoleteGroup": ciscoCasaObsoleteGroup,
       "ciscoCasaNotifGroup": ciscoCasaNotifGroup}
)
