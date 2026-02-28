# SNMP MIB module (CISCO-SDLLC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SDLLC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:16 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSnaSdllcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28)
)
if mibBuilder.loadTexts:
    ciscoSnaSdllcMIB.setRevisions(
        ("1995-08-21 00:00",
         "1998-12-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnaSdllcMIB.setLastUpdated("9812170000Z")
if mibBuilder.loadTexts:
    ciscoSnaSdllcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnaSdllcMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnaSdllcMIB.setDescription("This is the MIB module for objects used to manage SDLLC. Overview of SDLLC conversion MIB MIB description The SDLLC MIB includes read-only configuration and operational information on Cisco's implementation of SDLC to LLC2 media translation. The following example shows the entities managed by the SDLLC MIB. FEP/ == Token == CISCO A == WAN/RSRB == CISCO B == Serial == SDLC Host Ring line station |=============== LLC2 session ============|=== SDLC session ====| In this example configuration, CISCO B is performing the SDLLC conversion, and so we query CISCO B for this MIB. The SDLC device believes it is talking to the host via a direct SDLC session. The host believes it is talking to the SDLC station on the same token ring. CISCO A is also unaware of the SDLLC conversion going on at CISCO B; it just believes it has an RSRB session with its peer CISCO B to bridge two token ring separated by a WAN. So CISCO B is the only agent that can provide the SDLLC conversion details. We can combine this MIB with the CISCO-RSRB-MIB from either CISCO A or CISCO B to get a better picture of the network. This MIB has two tables: convSdllcPortTable has an entry for each serial interface for general SDLLC information on an interface, such as administered virtual MAC addresses and virtual ring and bridge numbers. This table is indexed by ifIndex. convSdllcAddrTable has an entry for each serial interface and SDLC address pair. It contains information specific to an SDLC address on an interface, such as the partner MAC address, XID value, and address state. This table is indexed by ifIndex and convSdllcAddrSdlcAddr (the address of the SDLC station). The above configuration would have a single entry in each table. If CISCO B had two serial lines configured for sdllc conversion, there would be two entries per table. If there were only one serial line, but it was multipoint and supported two sdlc addresses on the other end of the line, there would be a single entry in convSdllcPortTable, and two entries in convSdllcAddrTable. The MIB provides the following information for convSdllcPortTable: convSdllcPortVirtMacAddr - The locally administered MAC addressed assigned to the serial interface. Note that this address must always end in '00'. CISCO B replaces the 00 with the sdlc address of the serial device. For a multipoint configuration with two SDLC stations the llc2 side will 'see' two token ring stations with unique MAC addresses on the sdlc side. convSdllcPortVirtRing - The locally administered token ring number assigned to the serial interface. This gives the serial interface a token ring appearance to the llc2 side of the conversion, so that it appears that it is a token ring on the other side of a bridge. convSdllcPortBridge - The bridge number assigned to CISCO B convSdllcPortLlc2Ring - The token ring number on the LLC2 session side. In this case it is the RSRB virtual ring group number between CISCO A and CISCO B. convSdllcPortLocalAck - indicates whether local acknowledgement of SDLLC sessions is active. convSdllcPortLocalAckState - indicates the state of the local acknowledgement session. convSdllcPortMaxLlc2FrameSize - the largest I-frame size that can be sent or received on the LLC2 session. The MIB provides the following information for convSdllcAddrTable: convSdllcAddrSdlcAddr - The address of the SDLC station. convSdllcAddrPartnerMacAddr - The MAC address of the FEP, as specified with the sdllc partner command. convSdllcAddrXID - The IDBLK and IDNUM of the SDLC station; these must match the VTAM configured values convSdllcAddrState - indicates the state of the SDLLC conversion convSdllcAddrMaxSdlcFrameSize - the largest I-frame size that can be sent or received on the SDLC session. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_ConvSdllcObjects_ObjectIdentity = ObjectIdentity
convSdllcObjects = _ConvSdllcObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1)
)
_ConvSdllcPorts_ObjectIdentity = ObjectIdentity
convSdllcPorts = _ConvSdllcPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1)
)
_ConvSdllcPortTable_Object = MibTable
convSdllcPortTable = _ConvSdllcPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1)
)
if mibBuilder.loadTexts:
    convSdllcPortTable.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortTable.setDescription("Table of interfaces and SDLC addresses configured for SDLLC conversion")
_ConvSdllcPortEntry_Object = MibTableRow
convSdllcPortEntry = _ConvSdllcPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1)
)
convSdllcPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    convSdllcPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortEntry.setDescription("Status and configuration values for a specific SDLLC conversion interface and SDLC address. ")
_ConvSdllcPortVirtMacAddr_Type = MacAddress
_ConvSdllcPortVirtMacAddr_Object = MibTableColumn
convSdllcPortVirtMacAddr = _ConvSdllcPortVirtMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 1),
    _ConvSdllcPortVirtMacAddr_Type()
)
convSdllcPortVirtMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortVirtMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortVirtMacAddr.setDescription("The local administered virtual MAC address for the device on the serial interface.")
_ConvSdllcPortVirtRing_Type = Integer32
_ConvSdllcPortVirtRing_Object = MibTableColumn
convSdllcPortVirtRing = _ConvSdllcPortVirtRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 2),
    _ConvSdllcPortVirtRing_Type()
)
convSdllcPortVirtRing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortVirtRing.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortVirtRing.setDescription("The virtual ring number assigned to the serial interface.")
_ConvSdllcPortBridge_Type = Integer32
_ConvSdllcPortBridge_Object = MibTableColumn
convSdllcPortBridge = _ConvSdllcPortBridge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 3),
    _ConvSdllcPortBridge_Type()
)
convSdllcPortBridge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortBridge.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortBridge.setDescription("The bridge number assigned to SDLLC conversion.")
_ConvSdllcPortLlc2Ring_Type = Integer32
_ConvSdllcPortLlc2Ring_Object = MibTableColumn
convSdllcPortLlc2Ring = _ConvSdllcPortLlc2Ring_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 4),
    _ConvSdllcPortLlc2Ring_Type()
)
convSdllcPortLlc2Ring.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortLlc2Ring.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortLlc2Ring.setDescription("The ring number assigned to the LLC2 side of the SDLLC conversion.")
_ConvSdllcPortLocalAck_Type = TruthValue
_ConvSdllcPortLocalAck_Object = MibTableColumn
convSdllcPortLocalAck = _ConvSdllcPortLocalAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 5),
    _ConvSdllcPortLocalAck_Type()
)
convSdllcPortLocalAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortLocalAck.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortLocalAck.setDescription("Indicates if all SDLLC sessions are locally acknowledged. TRUE-> SDLLC sessions are locally acknowledged FALSE-> SDLLC sessions are not locally acknowledged ")


class _ConvSdllcPortLocalAckState_Type(Integer32):
    """Custom type convSdllcPortLocalAckState based on Integer32"""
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
              255)
        )
    )
    namedValues = NamedValues(
        *(("disconnected", 1),
          ("localDiscWait", 2),
          ("remDiscWait", 3),
          ("remWait", 4),
          ("localWait", 5),
          ("connectPending", 6),
          ("connected", 7),
          ("remQOnWait", 8),
          ("remQOffWait", 9),
          ("quenched", 10),
          ("unknown", 255))
    )


_ConvSdllcPortLocalAckState_Type.__name__ = "Integer32"
_ConvSdllcPortLocalAckState_Object = MibTableColumn
convSdllcPortLocalAckState = _ConvSdllcPortLocalAckState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 6),
    _ConvSdllcPortLocalAckState_Type()
)
convSdllcPortLocalAckState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortLocalAckState.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortLocalAckState.setDescription("State of the local acknowledgment session between two stations.")
_ConvSdllcPortMaxLlc2FrameSize_Type = Integer32
_ConvSdllcPortMaxLlc2FrameSize_Object = MibTableColumn
convSdllcPortMaxLlc2FrameSize = _ConvSdllcPortMaxLlc2FrameSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 1, 1, 1, 7),
    _ConvSdllcPortMaxLlc2FrameSize_Type()
)
convSdllcPortMaxLlc2FrameSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcPortMaxLlc2FrameSize.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortMaxLlc2FrameSize.setDescription("The largest information frame (I-frame) size that can be sent or received on the LLC2 session.")
_ConvSdllcAddrs_ObjectIdentity = ObjectIdentity
convSdllcAddrs = _ConvSdllcAddrs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2)
)
_ConvSdllcAddrTable_Object = MibTable
convSdllcAddrTable = _ConvSdllcAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1)
)
if mibBuilder.loadTexts:
    convSdllcAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrTable.setDescription("Table of SDLC addresses configured for SDLLC conversion on a particular interface.")
_ConvSdllcAddrEntry_Object = MibTableRow
convSdllcAddrEntry = _ConvSdllcAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1)
)
convSdllcAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SDLLC-MIB", "convSdllcAddrSdlcAddr"),
)
if mibBuilder.loadTexts:
    convSdllcAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrEntry.setDescription("Status and configuration values for a specific SDLLC conversion SDLC address. ")


class _ConvSdllcAddrSdlcAddr_Type(Integer32):
    """Custom type convSdllcAddrSdlcAddr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ConvSdllcAddrSdlcAddr_Type.__name__ = "Integer32"
_ConvSdllcAddrSdlcAddr_Object = MibTableColumn
convSdllcAddrSdlcAddr = _ConvSdllcAddrSdlcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1, 1),
    _ConvSdllcAddrSdlcAddr_Type()
)
convSdllcAddrSdlcAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    convSdllcAddrSdlcAddr.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrSdlcAddr.setDescription("The address of the SDLC station.")
_ConvSdllcAddrPartnerMacAddr_Type = MacAddress
_ConvSdllcAddrPartnerMacAddr_Object = MibTableColumn
convSdllcAddrPartnerMacAddr = _ConvSdllcAddrPartnerMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1, 2),
    _ConvSdllcAddrPartnerMacAddr_Type()
)
convSdllcAddrPartnerMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcAddrPartnerMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrPartnerMacAddr.setDescription("The MAC address of the LLC2 station, for device-initiated SDLLC connections.")


class _ConvSdllcAddrXID_Type(OctetString):
    """Custom type convSdllcAddrXID based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_ConvSdllcAddrXID_Type.__name__ = "OctetString"
_ConvSdllcAddrXID_Object = MibTableColumn
convSdllcAddrXID = _ConvSdllcAddrXID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1, 3),
    _ConvSdllcAddrXID_Type()
)
convSdllcAddrXID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcAddrXID.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrXID.setDescription("The XID value that is associated with the SDLC station. This value must match the host configured value.")


class _ConvSdllcAddrState_Type(Integer32):
    """Custom type convSdllcAddrState based on Integer32"""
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
        *(("disconnected", 1),
          ("sdlcDisconnecting", 2),
          ("sdlcPriConnecting", 3),
          ("netDisconnecting", 4),
          ("netConnecting", 5),
          ("sdlcSecConnecting", 6),
          ("connected", 7))
    )


_ConvSdllcAddrState_Type.__name__ = "Integer32"
_ConvSdllcAddrState_Object = MibTableColumn
convSdllcAddrState = _ConvSdllcAddrState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1, 4),
    _ConvSdllcAddrState_Type()
)
convSdllcAddrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcAddrState.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrState.setDescription("Current state of the SDLLC connection.")
_ConvSdllcAddrMaxSdlcFrameSize_Type = Integer32
_ConvSdllcAddrMaxSdlcFrameSize_Object = MibTableColumn
convSdllcAddrMaxSdlcFrameSize = _ConvSdllcAddrMaxSdlcFrameSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 1, 2, 1, 1, 5),
    _ConvSdllcAddrMaxSdlcFrameSize_Type()
)
convSdllcAddrMaxSdlcFrameSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    convSdllcAddrMaxSdlcFrameSize.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrMaxSdlcFrameSize.setDescription("The largest information frame (I-frame) size that can be sent or received on the SDLC session.")
_ConvSdllcNotificationPrefix_ObjectIdentity = ObjectIdentity
convSdllcNotificationPrefix = _ConvSdllcNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 2)
)
_ConvSdllcNotifications_ObjectIdentity = ObjectIdentity
convSdllcNotifications = _ConvSdllcNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 2, 0)
)
_SdllcMibConformance_ObjectIdentity = ObjectIdentity
sdllcMibConformance = _SdllcMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3)
)
_SdllcMibCompliances_ObjectIdentity = ObjectIdentity
sdllcMibCompliances = _SdllcMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3, 1)
)
_SdllcMibGroups_ObjectIdentity = ObjectIdentity
sdllcMibGroups = _SdllcMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3, 2)
)

# Managed Objects groups

convSdllcPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3, 2, 1)
)
convSdllcPortGroup.setObjects(
      *(("CISCO-SDLLC-MIB", "convSdllcPortVirtMacAddr"),
        ("CISCO-SDLLC-MIB", "convSdllcPortVirtRing"),
        ("CISCO-SDLLC-MIB", "convSdllcPortBridge"),
        ("CISCO-SDLLC-MIB", "convSdllcPortLlc2Ring"),
        ("CISCO-SDLLC-MIB", "convSdllcPortLocalAck"),
        ("CISCO-SDLLC-MIB", "convSdllcPortLocalAckState"),
        ("CISCO-SDLLC-MIB", "convSdllcPortMaxLlc2FrameSize"))
)
if mibBuilder.loadTexts:
    convSdllcPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcPortGroup.setDescription("A collection of objects providing configuration and operational information about an SDLLC port.")

convSdllcAddrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3, 2, 2)
)
convSdllcAddrGroup.setObjects(
      *(("CISCO-SDLLC-MIB", "convSdllcAddrPartnerMacAddr"),
        ("CISCO-SDLLC-MIB", "convSdllcAddrXID"),
        ("CISCO-SDLLC-MIB", "convSdllcAddrState"),
        ("CISCO-SDLLC-MIB", "convSdllcAddrMaxSdlcFrameSize"))
)
if mibBuilder.loadTexts:
    convSdllcAddrGroup.setStatus("current")
if mibBuilder.loadTexts:
    convSdllcAddrGroup.setDescription("A collection of objects providing configuration and operational information about an SDLC address.")


# Notification objects

convSdllcPeerStateChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 2, 0, 1)
)
convSdllcPeerStateChangeNotification.setObjects(
    ("CISCO-SDLLC-MIB", "convSdllcAddrState")
)
if mibBuilder.loadTexts:
    convSdllcPeerStateChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    convSdllcPeerStateChangeNotification.setDescription("This Notification indicates that the state of an SDLLC connection has transitioned to connected or disconnected.")


# Notifications groups


# Agent capabilities


# Module compliance

sdllcMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 28, 3, 1, 1)
)
sdllcMibCompliance.setObjects(
      *(("CISCO-SDLLC-MIB", "convSdllcPortGroup"),
        ("CISCO-SDLLC-MIB", "convSdllcAddrGroup"))
)
if mibBuilder.loadTexts:
    sdllcMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    sdllcMibCompliance.setDescription("The compliance statement for sdllc.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SDLLC-MIB",
    **{"ciscoSnaSdllcMIB": ciscoSnaSdllcMIB,
       "convSdllcObjects": convSdllcObjects,
       "convSdllcPorts": convSdllcPorts,
       "convSdllcPortTable": convSdllcPortTable,
       "convSdllcPortEntry": convSdllcPortEntry,
       "convSdllcPortVirtMacAddr": convSdllcPortVirtMacAddr,
       "convSdllcPortVirtRing": convSdllcPortVirtRing,
       "convSdllcPortBridge": convSdllcPortBridge,
       "convSdllcPortLlc2Ring": convSdllcPortLlc2Ring,
       "convSdllcPortLocalAck": convSdllcPortLocalAck,
       "convSdllcPortLocalAckState": convSdllcPortLocalAckState,
       "convSdllcPortMaxLlc2FrameSize": convSdllcPortMaxLlc2FrameSize,
       "convSdllcAddrs": convSdllcAddrs,
       "convSdllcAddrTable": convSdllcAddrTable,
       "convSdllcAddrEntry": convSdllcAddrEntry,
       "convSdllcAddrSdlcAddr": convSdllcAddrSdlcAddr,
       "convSdllcAddrPartnerMacAddr": convSdllcAddrPartnerMacAddr,
       "convSdllcAddrXID": convSdllcAddrXID,
       "convSdllcAddrState": convSdllcAddrState,
       "convSdllcAddrMaxSdlcFrameSize": convSdllcAddrMaxSdlcFrameSize,
       "convSdllcNotificationPrefix": convSdllcNotificationPrefix,
       "convSdllcNotifications": convSdllcNotifications,
       "convSdllcPeerStateChangeNotification": convSdllcPeerStateChangeNotification,
       "sdllcMibConformance": sdllcMibConformance,
       "sdllcMibCompliances": sdllcMibCompliances,
       "sdllcMibCompliance": sdllcMibCompliance,
       "sdllcMibGroups": sdllcMibGroups,
       "convSdllcPortGroup": convSdllcPortGroup,
       "convSdllcAddrGroup": convSdllcAddrGroup}
)
