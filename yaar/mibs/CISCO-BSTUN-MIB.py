# SNMP MIB module (CISCO-BSTUN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BSTUN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:24 2026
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

ciscoBstunMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35)
)
if mibBuilder.loadTexts:
    ciscoBstunMIB.setRevisions(
        ("2003-02-10 00:00",
         "2001-06-19 00:00",
         "1997-01-22 00:00",
         "1995-08-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBstunMIB.setLastUpdated("200302100000Z")
if mibBuilder.loadTexts:
    ciscoBstunMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBstunMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-bisync@cisco.com")
if mibBuilder.loadTexts:
    ciscoBstunMIB.setDescription("The MIB module for Block Serial Tunneling. Overview of BSTUN MIB MIB description The BSTUN MIB provides the configuration and operational information on Cisco's blocked serial tunnelling implementation. The following entities are managed: 1) Global BSTUN information 2) BSTUN groups 3) BSTUN ports 4) BSTUN routes The following example configuration shows how the BSTUN MIB returns BSTUN information, from either CISCO A or CISCO B. HOST == BSC == Cisco A == IP Network == Cisco B == BSC == BSC line line device 1) The BSTUN global entry identifies the IP address by which the router is known to other BSTUN peers, a configurable SAP value on which to listen to LLC2 peers, and keepalive values to maintain a session between TCP/IP peers. 2) The BSTUN group table identifies the BSTUN group number and protocol type that Cisco A and Cisco B use to route BSC traffic over the IP network. The table contains an entry for each BSTUN group defined on the router. (The group number must be the same in Cisco A and Cisco B, for traffic to flow from one router to the other.) 3) The BSTUN port table identifies the serial interface to the BSC line for which the router is doing serial tunnelling. The MIB also identifies the BSTUN group this interface is defined for, and identifies the default routing for unrecognized BSC addresses. There is a port entry for each BSTUN-enabled interface on the router. 4) The BSTUN route table has an entry for each address defined for routing within the BSTUN group, and an entry for the default routing if the 'bstun route all' command is configured. The route entry includes identification of the BSTUN peer, priority, state, and packet and byte counters. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_BstunObjects_ObjectIdentity = ObjectIdentity
bstunObjects = _BstunObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1)
)
_BstunGlobal_ObjectIdentity = ObjectIdentity
bstunGlobal = _BstunGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 1)
)
_BstunIPAddr_Type = IpAddress
_BstunIPAddr_Object = MibScalar
bstunIPAddr = _BstunIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 1, 1),
    _BstunIPAddr_Type()
)
bstunIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    bstunIPAddr.setDescription("The configured IP address used by the BSTUN component in this router.")


class _BstunLisnSap_Type(Integer32):
    """Custom type bstunLisnSap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BstunLisnSap_Type.__name__ = "Integer32"
_BstunLisnSap_Object = MibScalar
bstunLisnSap = _BstunLisnSap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 1, 2),
    _BstunLisnSap_Type()
)
bstunLisnSap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunLisnSap.setStatus("current")
if mibBuilder.loadTexts:
    bstunLisnSap.setDescription("The configured Listening SAP address used by the BSTUN component when routed via frame-relay local-ack in this router.")


class _BstunPeerKeepaliveInterval_Type(Integer32):
    """Custom type bstunPeerKeepaliveInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_BstunPeerKeepaliveInterval_Type.__name__ = "Integer32"
_BstunPeerKeepaliveInterval_Object = MibScalar
bstunPeerKeepaliveInterval = _BstunPeerKeepaliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 1, 3),
    _BstunPeerKeepaliveInterval_Type()
)
bstunPeerKeepaliveInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPeerKeepaliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    bstunPeerKeepaliveInterval.setUnits("deciseconds")
if mibBuilder.loadTexts:
    bstunPeerKeepaliveInterval.setDescription("The time interval between keepalives in this router.")


class _BstunPeerKeepaliveLimit_Type(Integer32):
    """Custom type bstunPeerKeepaliveLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 10),
    )


_BstunPeerKeepaliveLimit_Type.__name__ = "Integer32"
_BstunPeerKeepaliveLimit_Object = MibScalar
bstunPeerKeepaliveLimit = _BstunPeerKeepaliveLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 1, 4),
    _BstunPeerKeepaliveLimit_Type()
)
bstunPeerKeepaliveLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPeerKeepaliveLimit.setStatus("current")
if mibBuilder.loadTexts:
    bstunPeerKeepaliveLimit.setDescription("The number of keepalives which can be missed in a continuous interval before session declared down in this router.")
_BstunGroups_ObjectIdentity = ObjectIdentity
bstunGroups = _BstunGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2)
)
_BstunGroupTable_Object = MibTable
bstunGroupTable = _BstunGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1)
)
if mibBuilder.loadTexts:
    bstunGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupTable.setDescription("A table of entries representing BSTUN groups configured on the router. Each BSTUN-enabled interface is assigned to a BSTUN group, and packets can only travel between BSTUN-enabled interfaces in the same group.")
_BstunGroupEntry_Object = MibTableRow
bstunGroupEntry = _BstunGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1)
)
bstunGroupEntry.setIndexNames(
    (0, "CISCO-BSTUN-MIB", "bstunGroupIndex"),
)
if mibBuilder.loadTexts:
    bstunGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupEntry.setDescription("Status and parameter values for a group.")


class _BstunGroupIndex_Type(Integer32):
    """Custom type bstunGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BstunGroupIndex_Type.__name__ = "Integer32"
_BstunGroupIndex_Object = MibTableColumn
bstunGroupIndex = _BstunGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1, 1),
    _BstunGroupIndex_Type()
)
bstunGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    bstunGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupIndex.setDescription("The configured BSTUN group number. The significance of this number is that it must match the BSTUN group number configured in the router at the other end of the BSTUN tunnel.")


class _BstunProtocolType_Type(Integer32):
    """Custom type bstunProtocolType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("bsc", 1),
          ("adtVariPoll", 2),
          ("adtPollSelect", 3),
          ("adplex", 4),
          ("diebold", 5),
          ("asyncGeneric", 6),
          ("mdi", 7),
          ("mosec", 8),
          ("gddb", 9),
          ("apos", 10))
    )


_BstunProtocolType_Type.__name__ = "Integer32"
_BstunProtocolType_Object = MibTableColumn
bstunProtocolType = _BstunProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1, 2),
    _BstunProtocolType_Type()
)
bstunProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    bstunProtocolType.setDescription("The protocol type for this BSTUN group.")
_BstunLocalAck_Type = TruthValue
_BstunLocalAck_Object = MibTableColumn
bstunLocalAck = _BstunLocalAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1, 3),
    _BstunLocalAck_Type()
)
bstunLocalAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunLocalAck.setStatus("current")
if mibBuilder.loadTexts:
    bstunLocalAck.setDescription("Indicates if the BSTUN connection is locally acknowledged. TRUE-> BSTUN connection is locally acknowledged FALSE-> BSTUN connection is not locally acknowledged ")
_BstunGroupUnroutableTransmit_Type = Counter32
_BstunGroupUnroutableTransmit_Object = MibTableColumn
bstunGroupUnroutableTransmit = _BstunGroupUnroutableTransmit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1, 4),
    _BstunGroupUnroutableTransmit_Type()
)
bstunGroupUnroutableTransmit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunGroupUnroutableTransmit.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupUnroutableTransmit.setDescription("The number of unroutable frames received by this group from the remote partner. They were unroutable because the address was not recognized; that is there is no bstun route command configured for this address. This indicates that the configuration in this router is incompatible with the peer router.")
_BstunGroupUnroutableReceive_Type = Counter32
_BstunGroupUnroutableReceive_Object = MibTableColumn
bstunGroupUnroutableReceive = _BstunGroupUnroutableReceive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 2, 1, 1, 5),
    _BstunGroupUnroutableReceive_Type()
)
bstunGroupUnroutableReceive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunGroupUnroutableReceive.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupUnroutableReceive.setDescription("Count of frames received from a serial interface with an unsupported poll address. Note that there may be several ports configured within this bstun group; a non-zero value in this field indicates that a least one of these ports is receiving frames for which there are no bstun route commands configured. This indicates that the configuration in this router is incompatible with the configuration in at least one of the attached devices.")
_BstunPorts_ObjectIdentity = ObjectIdentity
bstunPorts = _BstunPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3)
)
_BstunPortTable_Object = MibTable
bstunPortTable = _BstunPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1)
)
if mibBuilder.loadTexts:
    bstunPortTable.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortTable.setDescription("A list of BSTUN-enabled interfaces (ports).")
_BstunPortEntry_Object = MibTableRow
bstunPortEntry = _BstunPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1, 1)
)
bstunPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    bstunPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortEntry.setDescription("Status and parameter values for a BSTUN port.")


class _BstunPortGroupNumber_Type(Integer32):
    """Custom type bstunPortGroupNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BstunPortGroupNumber_Type.__name__ = "Integer32"
_BstunPortGroupNumber_Object = MibTableColumn
bstunPortGroupNumber = _BstunPortGroupNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1, 1, 1),
    _BstunPortGroupNumber_Type()
)
bstunPortGroupNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPortGroupNumber.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortGroupNumber.setDescription("The group number to which the bstun port belongs. Frames will only be routed to other ports (on this or another router) in the same bstun group. This group should match a bstunGroupIndex in the bstunGroupTable.")


class _BstunPortDefaultPeerType_Type(Integer32):
    """Custom type bstunPortDefaultPeerType based on Integer32"""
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
          ("ip", 2),
          ("serial", 3),
          ("serialDirect", 4),
          ("serialFrameRelay", 5),
          ("serialLLC2", 6))
    )


_BstunPortDefaultPeerType_Type.__name__ = "Integer32"
_BstunPortDefaultPeerType_Object = MibTableColumn
bstunPortDefaultPeerType = _BstunPortDefaultPeerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1, 1, 2),
    _BstunPortDefaultPeerType_Type()
)
bstunPortDefaultPeerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerType.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerType.setDescription("The type of identification of the remote default partner. (This is as configured with the 'route all' command.) If ip then the value is in bstunPortDefaultPeerIP; if serial or serialDirect then the value is in bstunPortDefaultPeerSerial.")
_BstunPortDefaultPeerIP_Type = IpAddress
_BstunPortDefaultPeerIP_Object = MibTableColumn
bstunPortDefaultPeerIP = _BstunPortDefaultPeerIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1, 1, 3),
    _BstunPortDefaultPeerIP_Type()
)
bstunPortDefaultPeerIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerIP.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerIP.setDescription("The ip address of the remote default BSTUN partner, for unrecognized addresses. 0.0.0.0 if partner address type is not ip.")
_BstunPortDefaultPeerSerial_Type = InterfaceIndex
_BstunPortDefaultPeerSerial_Object = MibTableColumn
bstunPortDefaultPeerSerial = _BstunPortDefaultPeerSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 3, 1, 1, 4),
    _BstunPortDefaultPeerSerial_Type()
)
bstunPortDefaultPeerSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerSerial.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortDefaultPeerSerial.setDescription("If bstunRouteType is serial then this is the serial interface index of the point-to-point link to the remote partner; if bstunRouteType is serialDirect then the partner is in the local BSTUN. if bstunRouteType is ip then this field is 0.")
_BstunRoutes_ObjectIdentity = ObjectIdentity
bstunRoutes = _BstunRoutes_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4)
)
_BstunRouteTable_Object = MibTable
bstunRouteTable = _BstunRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1)
)
if mibBuilder.loadTexts:
    bstunRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteTable.setDescription("A table containing information about specific poll addresses. There is one table entry for each address configured by the BSTUN ROUTE command.")
_BstunRouteEntry_Object = MibTableRow
bstunRouteEntry = _BstunRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1)
)
bstunRouteEntry.setIndexNames(
    (0, "CISCO-BSTUN-MIB", "bstunRouteGroupIndex"),
    (0, "CISCO-BSTUN-MIB", "bstunRouteStationAddress"),
)
if mibBuilder.loadTexts:
    bstunRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteEntry.setDescription("The information regarding a single poll address.")


class _BstunRouteGroupIndex_Type(Integer32):
    """Custom type bstunRouteGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BstunRouteGroupIndex_Type.__name__ = "Integer32"
_BstunRouteGroupIndex_Object = MibTableColumn
bstunRouteGroupIndex = _BstunRouteGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 1),
    _BstunRouteGroupIndex_Type()
)
bstunRouteGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    bstunRouteGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteGroupIndex.setDescription("The index of the BSTUN Group owning this station.")


class _BstunRouteStationAddress_Type(Integer32):
    """Custom type bstunRouteStationAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_BstunRouteStationAddress_Type.__name__ = "Integer32"
_BstunRouteStationAddress_Object = MibTableColumn
bstunRouteStationAddress = _BstunRouteStationAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 2),
    _BstunRouteStationAddress_Type()
)
bstunRouteStationAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    bstunRouteStationAddress.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteStationAddress.setDescription("The poll address of the station. 256 indicates the ALL parameter on the STUN ROUTE command, which is the route for all unrecognized addresses.")


class _BstunRouteType_Type(Integer32):
    """Custom type bstunRouteType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("ip", 2),
          ("serial", 3),
          ("serialDirect", 4),
          ("serialFrameRelay", 5),
          ("serialLLC2", 6),
          ("bip", 7),
          ("apip", 8))
    )


_BstunRouteType_Type.__name__ = "Integer32"
_BstunRouteType_Object = MibTableColumn
bstunRouteType = _BstunRouteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 3),
    _BstunRouteType_Type()
)
bstunRouteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteType.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteType.setDescription("The type of identification of the remote partner. If ip then the value is in bstunRouteIP; if serial or serialDirect then the value is in bstunRouteSerial; if bip or apip then the value is in bstunRouteIP, bstunRouteBIPLocalPort and bstunRouteBIPForeignPort.")
_BstunRouteIP_Type = IpAddress
_BstunRouteIP_Object = MibTableColumn
bstunRouteIP = _BstunRouteIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 4),
    _BstunRouteIP_Type()
)
bstunRouteIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteIP.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteIP.setDescription("The ip address of the remote BSTUN partner. 0.0.0.0 if partner address type is not ip.")
_BstunRouteSerial_Type = InterfaceIndex
_BstunRouteSerial_Object = MibTableColumn
bstunRouteSerial = _BstunRouteSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 5),
    _BstunRouteSerial_Type()
)
bstunRouteSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteSerial.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteSerial.setDescription("If bstunRouteType is serial then this is the serial interface index of the point-to-point link to the remote partner; if bstunRouteType is serialDirect then the partner is in the local BSTUN. if bstunRouteType is ip then this field is 0.")


class _BstunRoutePriority_Type(Integer32):
    """Custom type bstunRoutePriority based on Integer32"""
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


_BstunRoutePriority_Type.__name__ = "Integer32"
_BstunRoutePriority_Object = MibTableColumn
bstunRoutePriority = _BstunRoutePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 6),
    _BstunRoutePriority_Type()
)
bstunRoutePriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRoutePriority.setStatus("current")
if mibBuilder.loadTexts:
    bstunRoutePriority.setDescription("The priority with which this station's traffic will be routed across the network.")


class _BstunRoutePeerState_Type(Integer32):
    """Custom type bstunRoutePeerState based on Integer32"""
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


_BstunRoutePeerState_Type.__name__ = "Integer32"
_BstunRoutePeerState_Object = MibTableColumn
bstunRoutePeerState = _BstunRoutePeerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 7),
    _BstunRoutePeerState_Type()
)
bstunRoutePeerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRoutePeerState.setStatus("current")
if mibBuilder.loadTexts:
    bstunRoutePeerState.setDescription("The state of the peer connection through the BSTUN tunnel.")
_BstunRouteRxPackets_Type = Counter32
_BstunRouteRxPackets_Object = MibTableColumn
bstunRouteRxPackets = _BstunRouteRxPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 8),
    _BstunRouteRxPackets_Type()
)
bstunRouteRxPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteRxPackets.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteRxPackets.setDescription("Count of frames received from the serial interface with this station's address.")
_BstunRouteTxPackets_Type = Counter32
_BstunRouteTxPackets_Object = MibTableColumn
bstunRouteTxPackets = _BstunRouteTxPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 9),
    _BstunRouteTxPackets_Type()
)
bstunRouteTxPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteTxPackets.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteTxPackets.setDescription("Count of frames transmitted at the serial interface with this station's address.")
_BstunRouteRxBytes_Type = Counter32
_BstunRouteRxBytes_Object = MibTableColumn
bstunRouteRxBytes = _BstunRouteRxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 10),
    _BstunRouteRxBytes_Type()
)
bstunRouteRxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteRxBytes.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteRxBytes.setDescription("Count of bytes received from the serial interface with this station's address.")
_BstunRouteTxBytes_Type = Counter32
_BstunRouteTxBytes_Object = MibTableColumn
bstunRouteTxBytes = _BstunRouteTxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 11),
    _BstunRouteTxBytes_Type()
)
bstunRouteTxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteTxBytes.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteTxBytes.setDescription("Count of bytes transmitted at the serial interface with this station's address.")


class _BstunRouteDLCI_Type(Integer32):
    """Custom type bstunRouteDLCI based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 1007),
    )


_BstunRouteDLCI_Type.__name__ = "Integer32"
_BstunRouteDLCI_Object = MibTableColumn
bstunRouteDLCI = _BstunRouteDLCI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 12),
    _BstunRouteDLCI_Type()
)
bstunRouteDLCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteDLCI.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteDLCI.setDescription("If bstunRouteType is serialFrameRelay or serialLLC2 then this is the frame relay dlci circuit used for the point-to-point link to the remote partner; if bstunRouteType is ip or serial then this field is 0.")


class _BstunRouteRSAP_Type(Integer32):
    """Custom type bstunRouteRSAP based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BstunRouteRSAP_Type.__name__ = "Integer32"
_BstunRouteRSAP_Object = MibTableColumn
bstunRouteRSAP = _BstunRouteRSAP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 13),
    _BstunRouteRSAP_Type()
)
bstunRouteRSAP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteRSAP.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteRSAP.setDescription("If bstunRouteType is serialLLC2 then this is the llc2 sap value used for the point-to-point link to the remote partner; if bstunRouteType is ip or serial or serialFrameRelay then this field is 0.")


class _BstunLLC2Priority_Type(Integer32):
    """Custom type bstunLLC2Priority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_BstunLLC2Priority_Type.__name__ = "Integer32"
_BstunLLC2Priority_Object = MibTableColumn
bstunLLC2Priority = _BstunLLC2Priority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 14),
    _BstunLLC2Priority_Type()
)
bstunLLC2Priority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunLLC2Priority.setStatus("current")
if mibBuilder.loadTexts:
    bstunLLC2Priority.setDescription("If bstunRouteType is serialLLC2 then this is the llc2 priority used for the point-to-point link to the remote partner; if bstunRouteType is ip or serial or serialFrameRelay then this field is 0.")


class _BstunRouteBIPPassive_Type(TruthValue):
    """Custom type bstunRouteBIPPassive based on TruthValue"""
    defaultValue = 2


_BstunRouteBIPPassive_Type.__name__ = "TruthValue"
_BstunRouteBIPPassive_Object = MibTableColumn
bstunRouteBIPPassive = _BstunRouteBIPPassive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 15),
    _BstunRouteBIPPassive_Type()
)
bstunRouteBIPPassive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteBIPPassive.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteBIPPassive.setDescription("Specifies whether the bip peer will wait for an inbound connection or actively connect to the remote peer.")


class _BstunRouteBIPLocalPort_Type(Integer32):
    """Custom type bstunRouteBIPLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 32000),
    )


_BstunRouteBIPLocalPort_Type.__name__ = "Integer32"
_BstunRouteBIPLocalPort_Object = MibTableColumn
bstunRouteBIPLocalPort = _BstunRouteBIPLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 16),
    _BstunRouteBIPLocalPort_Type()
)
bstunRouteBIPLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteBIPLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteBIPLocalPort.setDescription("If bstunRouteType is bip then this is the local port used when connecting to the remote peer.")


class _BstunRouteBIPForeignPort_Type(Integer32):
    """Custom type bstunRouteBIPForeignPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1025, 32000),
    )


_BstunRouteBIPForeignPort_Type.__name__ = "Integer32"
_BstunRouteBIPForeignPort_Object = MibTableColumn
bstunRouteBIPForeignPort = _BstunRouteBIPForeignPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 17),
    _BstunRouteBIPForeignPort_Type()
)
bstunRouteBIPForeignPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteBIPForeignPort.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteBIPForeignPort.setDescription("If bstunRouteType is bip then this is the for port used to connect to the remote peer.")


class _BstunRouteBIPDeviceStatus_Type(Bits):
    """Custom type bstunRouteBIPDeviceStatus based on Bits"""
    namedValues = NamedValues(
        *(("operationcheck", 0),
          ("reservedBit1", 1),
          ("datacheck", 2),
          ("equipmentcheck", 3),
          ("interventionrequired", 4),
          ("commandreject", 5),
          ("deviceinactive", 6),
          ("deviceactive", 7),
          ("reservedBit8", 8),
          ("deviceend", 9),
          ("unitspecify", 10),
          ("devicebusy", 11))
    )

_BstunRouteBIPDeviceStatus_Type.__name__ = "Bits"
_BstunRouteBIPDeviceStatus_Object = MibTableColumn
bstunRouteBIPDeviceStatus = _BstunRouteBIPDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 18),
    _BstunRouteBIPDeviceStatus_Type()
)
bstunRouteBIPDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteBIPDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteBIPDeviceStatus.setDescription("If bstunRouteType is bip then this indicates the OR bit mask status of the mapped bisync device: if no bits are set, indicates that the bisync device is up and operational. Bit 0, if set, indicates that the bisync device is reporting an operation check error. Bit 2, if set, indicates that the bisync device is reporting a data check error. Bit 3, if set, indicates that the bisync device is reporting an equipment check error. Bit 4, if set, indicates that the bisync device is reporting that intervention is required. Bit 5, if set, indicates that the bisync device is reporting that a command has been rejected. Bit 6, if set, indicates that the bisync device is not responding to polls. Bit 7, if set, indicates that the bisync device is now responding to polls and is operational. Bit 9, if set, indicates that the bisync device is reporting that is no longer busy. Bit 10, if set, indicates that the bisync device is reporting a device unit specify. Bit 11, if set, indicates that the bisync device is reporting a busy condition.")


class _BstunRouteAPIPHeaderVersion_Type(Integer32):
    """Custom type bstunRouteAPIPHeaderVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("v0", 1),
          ("v1", 2),
          ("v2", 3))
    )


_BstunRouteAPIPHeaderVersion_Type.__name__ = "Integer32"
_BstunRouteAPIPHeaderVersion_Object = MibTableColumn
bstunRouteAPIPHeaderVersion = _BstunRouteAPIPHeaderVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 1, 4, 1, 1, 19),
    _BstunRouteAPIPHeaderVersion_Type()
)
bstunRouteAPIPHeaderVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bstunRouteAPIPHeaderVersion.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteAPIPHeaderVersion.setDescription("Specifies the tunneling header format to use for APIP: v0, if set, indicates a 2 byte encapsulation header. The length of the header is included in the size of the sent packet. v1, if set, indicates a 2 byte encapsulation header. The length of the header is excluded from the size of the sent packet. v2, if set, indicates a 4 byte encapsulation header. The length of the header is excluded from the size of the sent packet.")
_BstunNotificationPrefix_ObjectIdentity = ObjectIdentity
bstunNotificationPrefix = _BstunNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 2)
)
_BstunNotifications_ObjectIdentity = ObjectIdentity
bstunNotifications = _BstunNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 2, 0)
)
_BstunMibConformance_ObjectIdentity = ObjectIdentity
bstunMibConformance = _BstunMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3)
)
_BstunMibCompliances_ObjectIdentity = ObjectIdentity
bstunMibCompliances = _BstunMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 1)
)
_BstunMibGroups_ObjectIdentity = ObjectIdentity
bstunMibGroups = _BstunMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2)
)

# Managed Objects groups

bstunGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 1)
)
bstunGlobalGroup.setObjects(
    ("CISCO-BSTUN-MIB", "bstunIPAddr")
)
if mibBuilder.loadTexts:
    bstunGlobalGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    bstunGlobalGroup.setDescription("A collection of objects providing global BSTUN information.")

bstunGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 2)
)
bstunGroupGroup.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunProtocolType"),
        ("CISCO-BSTUN-MIB", "bstunLocalAck"),
        ("CISCO-BSTUN-MIB", "bstunGroupUnroutableTransmit"),
        ("CISCO-BSTUN-MIB", "bstunGroupUnroutableReceive"))
)
if mibBuilder.loadTexts:
    bstunGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    bstunGroupGroup.setDescription("A collection of objects providing information about BSTUN groups .")

bstunPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 3)
)
bstunPortGroup.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunPortGroupNumber"),
        ("CISCO-BSTUN-MIB", "bstunPortDefaultPeerType"),
        ("CISCO-BSTUN-MIB", "bstunPortDefaultPeerIP"),
        ("CISCO-BSTUN-MIB", "bstunPortDefaultPeerSerial"))
)
if mibBuilder.loadTexts:
    bstunPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    bstunPortGroup.setDescription("A collection of objects providing information about BSTUN enabled interfaces.")

bstunRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 4)
)
bstunRouteGroup.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteType"),
        ("CISCO-BSTUN-MIB", "bstunRouteIP"),
        ("CISCO-BSTUN-MIB", "bstunRouteSerial"),
        ("CISCO-BSTUN-MIB", "bstunRoutePriority"),
        ("CISCO-BSTUN-MIB", "bstunRoutePeerState"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxBytes"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxBytes"))
)
if mibBuilder.loadTexts:
    bstunRouteGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    bstunRouteGroup.setDescription("A collection of objects providing information about BSTUN defined routes.")

bstunGlobalGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 5)
)
bstunGlobalGroupRev1.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunIPAddr"),
        ("CISCO-BSTUN-MIB", "bstunLisnSap"),
        ("CISCO-BSTUN-MIB", "bstunPeerKeepaliveInterval"),
        ("CISCO-BSTUN-MIB", "bstunPeerKeepaliveLimit"))
)
if mibBuilder.loadTexts:
    bstunGlobalGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    bstunGlobalGroupRev1.setDescription("A collection of objects providing global BSTUN information.")

bstunRouteGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 6)
)
bstunRouteGroupRev1.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteType"),
        ("CISCO-BSTUN-MIB", "bstunRouteIP"),
        ("CISCO-BSTUN-MIB", "bstunRouteSerial"),
        ("CISCO-BSTUN-MIB", "bstunRoutePriority"),
        ("CISCO-BSTUN-MIB", "bstunRoutePeerState"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxBytes"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxBytes"),
        ("CISCO-BSTUN-MIB", "bstunRouteDLCI"),
        ("CISCO-BSTUN-MIB", "bstunRouteRSAP"),
        ("CISCO-BSTUN-MIB", "bstunLLC2Priority"))
)
if mibBuilder.loadTexts:
    bstunRouteGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteGroupRev1.setDescription("A collection of objects providing information about BSTUN defined routes.")

bstunRouteGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 7)
)
bstunRouteGroupRev2.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteType"),
        ("CISCO-BSTUN-MIB", "bstunRouteIP"),
        ("CISCO-BSTUN-MIB", "bstunRouteSerial"),
        ("CISCO-BSTUN-MIB", "bstunRoutePriority"),
        ("CISCO-BSTUN-MIB", "bstunRoutePeerState"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxBytes"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxBytes"),
        ("CISCO-BSTUN-MIB", "bstunRouteDLCI"),
        ("CISCO-BSTUN-MIB", "bstunRouteRSAP"),
        ("CISCO-BSTUN-MIB", "bstunLLC2Priority"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPPassive"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPLocalPort"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPForeignPort"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPDeviceStatus"))
)
if mibBuilder.loadTexts:
    bstunRouteGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    bstunRouteGroupRev2.setDescription("A collection of objects providing information about BSTUN defined routes.")

bstunRouteBipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 10)
)
bstunRouteBipGroup.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteBIPPassive"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPDeviceStatus"))
)
if mibBuilder.loadTexts:
    bstunRouteBipGroup.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteBipGroup.setDescription("A objects providing information about BSTUN defined routes for BIP protocol.")

bstunRoutePortsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 11)
)
bstunRoutePortsGroup.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteBIPLocalPort"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPForeignPort"))
)
if mibBuilder.loadTexts:
    bstunRoutePortsGroup.setStatus("current")
if mibBuilder.loadTexts:
    bstunRoutePortsGroup.setDescription("A objects providing port number informaton information about BSTUN defined routes for BIP and APIP protocols.")

bstunRouteApipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 12)
)
bstunRouteApipGroup.setObjects(
    ("CISCO-BSTUN-MIB", "bstunRouteAPIPHeaderVersion")
)
if mibBuilder.loadTexts:
    bstunRouteApipGroup.setStatus("current")
if mibBuilder.loadTexts:
    bstunRouteApipGroup.setDescription("A objects providing information about BSTUN defined routes for APIP protocol.")


# Notification objects

bstunPeerStateChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 2, 0, 1)
)
bstunPeerStateChangeNotification.setObjects(
    ("CISCO-BSTUN-MIB", "bstunRoutePeerState")
)
if mibBuilder.loadTexts:
    bstunPeerStateChangeNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    bstunPeerStateChangeNotification.setDescription("This notification indicates that the state of a BSTUN route has transitioned to active (connected) or inactive (dead or closed).")

bstunPeerStateChangeNotification2 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 2, 0, 2)
)
bstunPeerStateChangeNotification2.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRoutePeerState"),
        ("CISCO-BSTUN-MIB", "bstunRouteType"),
        ("CISCO-BSTUN-MIB", "bstunRouteRxPackets"),
        ("CISCO-BSTUN-MIB", "bstunRouteTxPackets"))
)
if mibBuilder.loadTexts:
    bstunPeerStateChangeNotification2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bstunPeerStateChangeNotification2.setDescription("This notification indicates that the state of a BSTUN route has transitioned to active (connected) or inactive (dead or closed).")

bstunCUStatusChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 2, 0, 3)
)
bstunCUStatusChangeNotification.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunRouteIP"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPForeignPort"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPLocalPort"),
        ("CISCO-BSTUN-MIB", "bstunRouteBIPDeviceStatus"))
)
if mibBuilder.loadTexts:
    bstunCUStatusChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bstunCUStatusChangeNotification.setDescription("This notification is generated when a mapped BIP bisync device state has changed.")


# Notifications groups

bstunNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 8)
)
bstunNotificationGroup.setObjects(
    ("CISCO-BSTUN-MIB", "bstunPeerStateChangeNotification")
)
if mibBuilder.loadTexts:
    bstunNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    bstunNotificationGroup.setDescription("A collection of notifications. ")

bstunNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 2, 9)
)
bstunNotificationGroupRev1.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunPeerStateChangeNotification2"),
        ("CISCO-BSTUN-MIB", "bstunCUStatusChangeNotification"))
)
if mibBuilder.loadTexts:
    bstunNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bstunNotificationGroupRev1.setDescription("A collection of notifications. ")


# Agent capabilities


# Module compliance

bstunMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 1, 1)
)
bstunMibCompliance.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunGlobalGroup"),
        ("CISCO-BSTUN-MIB", "bstunGroupGroup"),
        ("CISCO-BSTUN-MIB", "bstunPortGroup"),
        ("CISCO-BSTUN-MIB", "bstunRouteGroup"))
)
if mibBuilder.loadTexts:
    bstunMibCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    bstunMibCompliance.setDescription("The compliance statement for BSTUN.")

bstunMibComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 1, 2)
)
bstunMibComplianceRev1.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunGlobalGroupRev1"),
        ("CISCO-BSTUN-MIB", "bstunGroupGroup"),
        ("CISCO-BSTUN-MIB", "bstunPortGroup"),
        ("CISCO-BSTUN-MIB", "bstunRouteGroupRev1"))
)
if mibBuilder.loadTexts:
    bstunMibComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    bstunMibComplianceRev1.setDescription("The compliance statement for all Cisco systems that implement BSTUN functions.")

bstunMibComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 1, 3)
)
bstunMibComplianceRev2.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunGlobalGroupRev1"),
        ("CISCO-BSTUN-MIB", "bstunGroupGroup"),
        ("CISCO-BSTUN-MIB", "bstunPortGroup"),
        ("CISCO-BSTUN-MIB", "bstunRouteGroupRev2"),
        ("CISCO-BSTUN-MIB", "bstunNotificationGroupRev1"))
)
if mibBuilder.loadTexts:
    bstunMibComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    bstunMibComplianceRev2.setDescription("The compliance statement for all Cisco systems that implement BSTUN functions.")

bstunMibComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 35, 3, 1, 4)
)
bstunMibComplianceRev3.setObjects(
      *(("CISCO-BSTUN-MIB", "bstunGlobalGroupRev1"),
        ("CISCO-BSTUN-MIB", "bstunGroupGroup"),
        ("CISCO-BSTUN-MIB", "bstunPortGroup"),
        ("CISCO-BSTUN-MIB", "bstunRouteGroupRev1"),
        ("CISCO-BSTUN-MIB", "bstunNotificationGroupRev1"),
        ("CISCO-BSTUN-MIB", "bstunRouteBipGroup"),
        ("CISCO-BSTUN-MIB", "bstunRoutePortsGroup"),
        ("CISCO-BSTUN-MIB", "bstunRouteApipGroup"))
)
if mibBuilder.loadTexts:
    bstunMibComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bstunMibComplianceRev3.setDescription("The compliance statement for all Cisco systems that implement BSTUN functions.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BSTUN-MIB",
    **{"ciscoBstunMIB": ciscoBstunMIB,
       "bstunObjects": bstunObjects,
       "bstunGlobal": bstunGlobal,
       "bstunIPAddr": bstunIPAddr,
       "bstunLisnSap": bstunLisnSap,
       "bstunPeerKeepaliveInterval": bstunPeerKeepaliveInterval,
       "bstunPeerKeepaliveLimit": bstunPeerKeepaliveLimit,
       "bstunGroups": bstunGroups,
       "bstunGroupTable": bstunGroupTable,
       "bstunGroupEntry": bstunGroupEntry,
       "bstunGroupIndex": bstunGroupIndex,
       "bstunProtocolType": bstunProtocolType,
       "bstunLocalAck": bstunLocalAck,
       "bstunGroupUnroutableTransmit": bstunGroupUnroutableTransmit,
       "bstunGroupUnroutableReceive": bstunGroupUnroutableReceive,
       "bstunPorts": bstunPorts,
       "bstunPortTable": bstunPortTable,
       "bstunPortEntry": bstunPortEntry,
       "bstunPortGroupNumber": bstunPortGroupNumber,
       "bstunPortDefaultPeerType": bstunPortDefaultPeerType,
       "bstunPortDefaultPeerIP": bstunPortDefaultPeerIP,
       "bstunPortDefaultPeerSerial": bstunPortDefaultPeerSerial,
       "bstunRoutes": bstunRoutes,
       "bstunRouteTable": bstunRouteTable,
       "bstunRouteEntry": bstunRouteEntry,
       "bstunRouteGroupIndex": bstunRouteGroupIndex,
       "bstunRouteStationAddress": bstunRouteStationAddress,
       "bstunRouteType": bstunRouteType,
       "bstunRouteIP": bstunRouteIP,
       "bstunRouteSerial": bstunRouteSerial,
       "bstunRoutePriority": bstunRoutePriority,
       "bstunRoutePeerState": bstunRoutePeerState,
       "bstunRouteRxPackets": bstunRouteRxPackets,
       "bstunRouteTxPackets": bstunRouteTxPackets,
       "bstunRouteRxBytes": bstunRouteRxBytes,
       "bstunRouteTxBytes": bstunRouteTxBytes,
       "bstunRouteDLCI": bstunRouteDLCI,
       "bstunRouteRSAP": bstunRouteRSAP,
       "bstunLLC2Priority": bstunLLC2Priority,
       "bstunRouteBIPPassive": bstunRouteBIPPassive,
       "bstunRouteBIPLocalPort": bstunRouteBIPLocalPort,
       "bstunRouteBIPForeignPort": bstunRouteBIPForeignPort,
       "bstunRouteBIPDeviceStatus": bstunRouteBIPDeviceStatus,
       "bstunRouteAPIPHeaderVersion": bstunRouteAPIPHeaderVersion,
       "bstunNotificationPrefix": bstunNotificationPrefix,
       "bstunNotifications": bstunNotifications,
       "bstunPeerStateChangeNotification": bstunPeerStateChangeNotification,
       "bstunPeerStateChangeNotification2": bstunPeerStateChangeNotification2,
       "bstunCUStatusChangeNotification": bstunCUStatusChangeNotification,
       "bstunMibConformance": bstunMibConformance,
       "bstunMibCompliances": bstunMibCompliances,
       "bstunMibCompliance": bstunMibCompliance,
       "bstunMibComplianceRev1": bstunMibComplianceRev1,
       "bstunMibComplianceRev2": bstunMibComplianceRev2,
       "bstunMibComplianceRev3": bstunMibComplianceRev3,
       "bstunMibGroups": bstunMibGroups,
       "bstunGlobalGroup": bstunGlobalGroup,
       "bstunGroupGroup": bstunGroupGroup,
       "bstunPortGroup": bstunPortGroup,
       "bstunRouteGroup": bstunRouteGroup,
       "bstunGlobalGroupRev1": bstunGlobalGroupRev1,
       "bstunRouteGroupRev1": bstunRouteGroupRev1,
       "bstunRouteGroupRev2": bstunRouteGroupRev2,
       "bstunNotificationGroup": bstunNotificationGroup,
       "bstunNotificationGroupRev1": bstunNotificationGroupRev1,
       "bstunRouteBipGroup": bstunRouteBipGroup,
       "bstunRoutePortsGroup": bstunRoutePortsGroup,
       "bstunRouteApipGroup": bstunRouteApipGroup}
)
