# SNMP MIB module (CISCO-STUN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-STUN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:07 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoStunMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30)
)
if mibBuilder.loadTexts:
    ciscoStunMIB.setRevisions(
        ("1995-08-21 00:00",
         "1995-03-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoStunMIB.setLastUpdated("9508210000Z")
if mibBuilder.loadTexts:
    ciscoStunMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoStunMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS e-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoStunMIB.setDescription("The MIB module for serial Tunneling. Overview of STUN MIB MIB description The STUN MIB provides the configuration and operational information on Cisco's serial tunnelling implementation. The following entities are managed: 1) Global STUN information 2) STUN groups 3) STUN ports 4) STUN routes The following example configuration shows how the STUN MIB returns STUN information, from either CISCO A or CISCO B. HOST == SDLC == Cisco A == IP Network == Cisco B == SDLC == SDLC line line device 1) The STUN global entry identifies the IP address by which the router is known to other STUN peers. 2) The STUN group table identifies the STUN group number and protocol type that Cisco A and Cisco B use to route SDLC traffic over the IP network. The table contains an entry for each STUN group defined on the router. 3) The STUN port table identifies the serial interface to the SDLC line for which the router is doing serial tunnelling. The MIB also identifies the STUN group this interface is defined for, and identifies the default routing for unrecognized SDLC addresses. There is a port entry for each STUN-enabled interface on the router. 4) The STUN route table has an entry for each address defined for routing within the STUN group, and an entry for the default routing if the 'stun route all' command is configured. The route entry includes identification of the STUN peer, priority, state, whether local acknowledgment is enabled, and packet and byte counters. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_StunObjects_ObjectIdentity = ObjectIdentity
stunObjects = _StunObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1)
)
_StunGlobal_ObjectIdentity = ObjectIdentity
stunGlobal = _StunGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 1)
)
_StunIPAddr_Type = IpAddress
_StunIPAddr_Object = MibScalar
stunIPAddr = _StunIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 1, 1),
    _StunIPAddr_Type()
)
stunIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    stunIPAddr.setDescription("The configured IP address used for all serial tunnelling in this router.")
_StunGroups_ObjectIdentity = ObjectIdentity
stunGroups = _StunGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 2)
)
_StunGroupTable_Object = MibTable
stunGroupTable = _StunGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 2, 1)
)
if mibBuilder.loadTexts:
    stunGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    stunGroupTable.setDescription("A table of entries representing STUN groups configured on the router. Each STUN-enabled interface is assigned to a STUN group, and packets can only travel between STUN-enabled interfaces in the same group.")
_StunGroupEntry_Object = MibTableRow
stunGroupEntry = _StunGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 2, 1, 1)
)
stunGroupEntry.setIndexNames(
    (0, "CISCO-STUN-MIB", "stunGroupIndex"),
)
if mibBuilder.loadTexts:
    stunGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    stunGroupEntry.setDescription("Status and parameter values for a group.")


class _StunGroupIndex_Type(Integer32):
    """Custom type stunGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_StunGroupIndex_Type.__name__ = "Integer32"
_StunGroupIndex_Object = MibTableColumn
stunGroupIndex = _StunGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 2, 1, 1, 1),
    _StunGroupIndex_Type()
)
stunGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stunGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    stunGroupIndex.setDescription("The configured STUN group number.")


class _StunProtocolType_Type(Integer32):
    """Custom type stunProtocolType based on Integer32"""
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
        *(("basic", 1),
          ("sdlc", 2),
          ("sdlctg", 3),
          ("custom", 4))
    )


_StunProtocolType_Type.__name__ = "Integer32"
_StunProtocolType_Object = MibTableColumn
stunProtocolType = _StunProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 2, 1, 1, 2),
    _StunProtocolType_Type()
)
stunProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    stunProtocolType.setDescription("The protocol type for this STUN group.")
_StunPorts_ObjectIdentity = ObjectIdentity
stunPorts = _StunPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3)
)
_StunPortTable_Object = MibTable
stunPortTable = _StunPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1)
)
if mibBuilder.loadTexts:
    stunPortTable.setStatus("current")
if mibBuilder.loadTexts:
    stunPortTable.setDescription("A list of STUN-enabled interfaces (ports).")
_StunPortEntry_Object = MibTableRow
stunPortEntry = _StunPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1, 1)
)
stunPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    stunPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    stunPortEntry.setDescription("Status and parameter values for a STUN port.")


class _StunPortGroupIndex_Type(Integer32):
    """Custom type stunPortGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_StunPortGroupIndex_Type.__name__ = "Integer32"
_StunPortGroupIndex_Object = MibTableColumn
stunPortGroupIndex = _StunPortGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1, 1, 1),
    _StunPortGroupIndex_Type()
)
stunPortGroupIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunPortGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    stunPortGroupIndex.setDescription("The group number to which the stun port belongs. Frames will only be routed to other ports (on this or another router) in the same stun group. This group must match a stunGroupIndex in the stunGroupTable.")


class _StunPortDefaultPeerType_Type(Integer32):
    """Custom type stunPortDefaultPeerType based on Integer32"""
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
          ("ip", 2),
          ("direct", 3),
          ("frameRelay", 4))
    )


_StunPortDefaultPeerType_Type.__name__ = "Integer32"
_StunPortDefaultPeerType_Object = MibTableColumn
stunPortDefaultPeerType = _StunPortDefaultPeerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1, 1, 2),
    _StunPortDefaultPeerType_Type()
)
stunPortDefaultPeerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunPortDefaultPeerType.setStatus("current")
if mibBuilder.loadTexts:
    stunPortDefaultPeerType.setDescription("The type of identification of the default partner for unrecognized addresses. If there is no default route then the stunRouteType field of stunPortDefaultRemote is 'other'. If ip then the value is in stunRouteIP; if serial or serialDirect then the value is in stunRouteSerial.")
_StunPortDefaultPeerIP_Type = IpAddress
_StunPortDefaultPeerIP_Object = MibTableColumn
stunPortDefaultPeerIP = _StunPortDefaultPeerIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1, 1, 3),
    _StunPortDefaultPeerIP_Type()
)
stunPortDefaultPeerIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunPortDefaultPeerIP.setStatus("current")
if mibBuilder.loadTexts:
    stunPortDefaultPeerIP.setDescription("The ip address of the remote default STUN partner, for unrecognized addresses. 0.0.0.0 is returned if the default route type is not ip.")
_StunPortDefaultPeerSerialInterface_Type = InterfaceIndex
_StunPortDefaultPeerSerialInterface_Object = MibTableColumn
stunPortDefaultPeerSerialInterface = _StunPortDefaultPeerSerialInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 3, 1, 1, 4),
    _StunPortDefaultPeerSerialInterface_Type()
)
stunPortDefaultPeerSerialInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunPortDefaultPeerSerialInterface.setStatus("current")
if mibBuilder.loadTexts:
    stunPortDefaultPeerSerialInterface.setDescription("If stunRouteType is serial then this is the serial interface index of the point-to-point link to the remote partner; if stunRouteType is serialDirect then the partner is in the local STUN. if stunRouteType is ip then this field is 0.")
_StunRoutes_ObjectIdentity = ObjectIdentity
stunRoutes = _StunRoutes_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4)
)
_StunRouteTable_Object = MibTable
stunRouteTable = _StunRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1)
)
if mibBuilder.loadTexts:
    stunRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteTable.setDescription("A table containing information about specific SDLC addresses. There is one table entry for each SDLC address configured by the STUN ROUTE command.")
_StunRouteEntry_Object = MibTableRow
stunRouteEntry = _StunRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1)
)
stunRouteEntry.setIndexNames(
    (0, "CISCO-STUN-MIB", "stunGroupIndex"),
    (0, "CISCO-STUN-MIB", "stunRouteStationAddress"),
)
if mibBuilder.loadTexts:
    stunRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteEntry.setDescription("The information regarding a single STUN address.")


class _StunRouteStationAddress_Type(Integer32):
    """Custom type stunRouteStationAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_StunRouteStationAddress_Type.__name__ = "Integer32"
_StunRouteStationAddress_Object = MibTableColumn
stunRouteStationAddress = _StunRouteStationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 1),
    _StunRouteStationAddress_Type()
)
stunRouteStationAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    stunRouteStationAddress.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteStationAddress.setDescription("The poll address of the station. 256 indicates the ALL parameter on the STUN ROUTE command, which is the route for all unrecognized addresses.")


class _StunRouteType_Type(Integer32):
    """Custom type stunRouteType based on Integer32"""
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
          ("ip", 2),
          ("direct", 3),
          ("frameRelay", 4))
    )


_StunRouteType_Type.__name__ = "Integer32"
_StunRouteType_Object = MibTableColumn
stunRouteType = _StunRouteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 2),
    _StunRouteType_Type()
)
stunRouteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteType.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteType.setDescription("The type of identification of the remote partner.")
_StunRouteRemoteIP_Type = IpAddress
_StunRouteRemoteIP_Object = MibTableColumn
stunRouteRemoteIP = _StunRouteRemoteIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 3),
    _StunRouteRemoteIP_Type()
)
stunRouteRemoteIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteRemoteIP.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteRemoteIP.setDescription("The ip address of the remote STUN partner. 0.0.0.0 if partner type is not ip.")
_StunRouteSerialInterface_Type = InterfaceIndex
_StunRouteSerialInterface_Object = MibTableColumn
stunRouteSerialInterface = _StunRouteSerialInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 4),
    _StunRouteSerialInterface_Type()
)
stunRouteSerialInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteSerialInterface.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteSerialInterface.setDescription("The local interface index to the remote partner. 0 is returned if the partner type is not direct or frameRelay.")


class _StunRoutePriority_Type(Integer32):
    """Custom type stunRoutePriority based on Integer32"""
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
        *(("low", 1),
          ("normal", 2),
          ("medium", 3),
          ("high", 4))
    )


_StunRoutePriority_Type.__name__ = "Integer32"
_StunRoutePriority_Object = MibTableColumn
stunRoutePriority = _StunRoutePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 5),
    _StunRoutePriority_Type()
)
stunRoutePriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRoutePriority.setStatus("current")
if mibBuilder.loadTexts:
    stunRoutePriority.setDescription("The priority with which this station's traffic will be routed across the network.")


class _StunRoutePeerState_Type(Integer32):
    """Custom type stunRoutePeerState based on Integer32"""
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
        *(("dead", 1),
          ("closed", 2),
          ("opening", 3),
          ("openWait", 4),
          ("connected", 5),
          ("direct", 6))
    )


_StunRoutePeerState_Type.__name__ = "Integer32"
_StunRoutePeerState_Object = MibTableColumn
stunRoutePeerState = _StunRoutePeerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 6),
    _StunRoutePeerState_Type()
)
stunRoutePeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRoutePeerState.setStatus("current")
if mibBuilder.loadTexts:
    stunRoutePeerState.setDescription("The state of the peer connection through the STUN tunnel.")
_StunRouteLocalAck_Type = TruthValue
_StunRouteLocalAck_Object = MibTableColumn
stunRouteLocalAck = _StunRouteLocalAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 7),
    _StunRouteLocalAck_Type()
)
stunRouteLocalAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteLocalAck.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteLocalAck.setDescription("Indicates if the STUN connection is locally acknowledged. TRUE-> STUN connection is locally acknowledged FALSE-> STUN connection is not locally acknowledged ")
_StunRouteRxPackets_Type = Counter32
_StunRouteRxPackets_Object = MibTableColumn
stunRouteRxPackets = _StunRouteRxPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 8),
    _StunRouteRxPackets_Type()
)
stunRouteRxPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteRxPackets.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteRxPackets.setDescription("Count of frames received from the serial interface with this station's address.")
_StunRouteTxPackets_Type = Counter32
_StunRouteTxPackets_Object = MibTableColumn
stunRouteTxPackets = _StunRouteTxPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 9),
    _StunRouteTxPackets_Type()
)
stunRouteTxPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteTxPackets.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteTxPackets.setDescription("Count of frames transmitted at the serial interface with this station's address.")
_StunRouteRxBytes_Type = Counter32
_StunRouteRxBytes_Object = MibTableColumn
stunRouteRxBytes = _StunRouteRxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 10),
    _StunRouteRxBytes_Type()
)
stunRouteRxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteRxBytes.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteRxBytes.setDescription("Count of bytes received from the serial interface with this station's address.")
_StunRouteTxBytes_Type = Counter32
_StunRouteTxBytes_Object = MibTableColumn
stunRouteTxBytes = _StunRouteTxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 1, 4, 1, 1, 11),
    _StunRouteTxBytes_Type()
)
stunRouteTxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    stunRouteTxBytes.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteTxBytes.setDescription("Count of bytes transmitted at the serial interface with this station's address.")
_StunNotificationPrefix_ObjectIdentity = ObjectIdentity
stunNotificationPrefix = _StunNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 2)
)
_StunNotifications_ObjectIdentity = ObjectIdentity
stunNotifications = _StunNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 2, 0)
)
_StunMibConformance_ObjectIdentity = ObjectIdentity
stunMibConformance = _StunMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3)
)
_StunMibCompliances_ObjectIdentity = ObjectIdentity
stunMibCompliances = _StunMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 1)
)
_StunMibGroups_ObjectIdentity = ObjectIdentity
stunMibGroups = _StunMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 2)
)

# Managed Objects groups

stunGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 2, 1)
)
stunGlobalGroup.setObjects(
    ("CISCO-STUN-MIB", "stunIPAddr")
)
if mibBuilder.loadTexts:
    stunGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    stunGlobalGroup.setDescription("A collection of objects providing global STUN information.")

stunGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 2, 2)
)
stunGroupGroup.setObjects(
    ("CISCO-STUN-MIB", "stunProtocolType")
)
if mibBuilder.loadTexts:
    stunGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    stunGroupGroup.setDescription("A collection of objects providing information about STUN groups .")

stunPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 2, 3)
)
stunPortGroup.setObjects(
      *(("CISCO-STUN-MIB", "stunPortGroupIndex"),
        ("CISCO-STUN-MIB", "stunPortDefaultPeerType"),
        ("CISCO-STUN-MIB", "stunPortDefaultPeerIP"),
        ("CISCO-STUN-MIB", "stunPortDefaultPeerSerialInterface"))
)
if mibBuilder.loadTexts:
    stunPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    stunPortGroup.setDescription("A collection of objects providing information about STUN enabled interfaces.")

stunRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 2, 4)
)
stunRouteGroup.setObjects(
      *(("CISCO-STUN-MIB", "stunRouteType"),
        ("CISCO-STUN-MIB", "stunRouteRemoteIP"),
        ("CISCO-STUN-MIB", "stunRouteSerialInterface"),
        ("CISCO-STUN-MIB", "stunRoutePriority"),
        ("CISCO-STUN-MIB", "stunRoutePeerState"),
        ("CISCO-STUN-MIB", "stunRouteLocalAck"),
        ("CISCO-STUN-MIB", "stunRouteRxPackets"),
        ("CISCO-STUN-MIB", "stunRouteTxPackets"),
        ("CISCO-STUN-MIB", "stunRouteRxBytes"),
        ("CISCO-STUN-MIB", "stunRouteTxBytes"))
)
if mibBuilder.loadTexts:
    stunRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    stunRouteGroup.setDescription("A collection of objects providing information about STUN defined routes.")


# Notification objects

stunPeerStateChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 2, 0, 1)
)
stunPeerStateChangeNotification.setObjects(
    ("CISCO-STUN-MIB", "stunRoutePeerState")
)
if mibBuilder.loadTexts:
    stunPeerStateChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stunPeerStateChangeNotification.setDescription("This notification indicates that the state of a STUN route has transitioned to active (connected or direct) or inactive (dead or closed).")


# Notifications groups


# Agent capabilities


# Module compliance

stunMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 30, 3, 1, 1)
)
stunMibCompliance.setObjects(
      *(("CISCO-STUN-MIB", "stunGlobalGroup"),
        ("CISCO-STUN-MIB", "stunGroupGroup"),
        ("CISCO-STUN-MIB", "stunPortGroup"),
        ("CISCO-STUN-MIB", "stunRouteGroup"))
)
if mibBuilder.loadTexts:
    stunMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    stunMibCompliance.setDescription("The compliance statement for STUN.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-STUN-MIB",
    **{"ciscoStunMIB": ciscoStunMIB,
       "stunObjects": stunObjects,
       "stunGlobal": stunGlobal,
       "stunIPAddr": stunIPAddr,
       "stunGroups": stunGroups,
       "stunGroupTable": stunGroupTable,
       "stunGroupEntry": stunGroupEntry,
       "stunGroupIndex": stunGroupIndex,
       "stunProtocolType": stunProtocolType,
       "stunPorts": stunPorts,
       "stunPortTable": stunPortTable,
       "stunPortEntry": stunPortEntry,
       "stunPortGroupIndex": stunPortGroupIndex,
       "stunPortDefaultPeerType": stunPortDefaultPeerType,
       "stunPortDefaultPeerIP": stunPortDefaultPeerIP,
       "stunPortDefaultPeerSerialInterface": stunPortDefaultPeerSerialInterface,
       "stunRoutes": stunRoutes,
       "stunRouteTable": stunRouteTable,
       "stunRouteEntry": stunRouteEntry,
       "stunRouteStationAddress": stunRouteStationAddress,
       "stunRouteType": stunRouteType,
       "stunRouteRemoteIP": stunRouteRemoteIP,
       "stunRouteSerialInterface": stunRouteSerialInterface,
       "stunRoutePriority": stunRoutePriority,
       "stunRoutePeerState": stunRoutePeerState,
       "stunRouteLocalAck": stunRouteLocalAck,
       "stunRouteRxPackets": stunRouteRxPackets,
       "stunRouteTxPackets": stunRouteTxPackets,
       "stunRouteRxBytes": stunRouteRxBytes,
       "stunRouteTxBytes": stunRouteTxBytes,
       "stunNotificationPrefix": stunNotificationPrefix,
       "stunNotifications": stunNotifications,
       "stunPeerStateChangeNotification": stunPeerStateChangeNotification,
       "stunMibConformance": stunMibConformance,
       "stunMibCompliances": stunMibCompliances,
       "stunMibCompliance": stunMibCompliance,
       "stunMibGroups": stunMibGroups,
       "stunGlobalGroup": stunGlobalGroup,
       "stunGroupGroup": stunGroupGroup,
       "stunPortGroup": stunPortGroup,
       "stunRouteGroup": stunRouteGroup}
)
