# SNMP MIB module (CISCO-WAN-RPM-CONN-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-RPM-CONN-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:20 2026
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

(cwAtmChanCnfgEntry,) = mibBuilder.importSymbols(
    "CISCO-WAN-ATM-CONN-MIB",
    "cwAtmChanCnfgEntry")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoWanRpmConnExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9)
)
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIB.setRevisions(
        ("2002-05-21 00:00",
         "2002-03-18 00:00",
         "1999-09-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIB.setLastUpdated("200205210000Z")
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIB.setDescription("This MIB together with the CISCO-WAN-ATM-CONN-MIB support provisioning of PVC endpoints and SPVCs on the MGX's Route Processor Module (RPM).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwRpmConnExtMIBObjects_ObjectIdentity = ObjectIdentity
cwRpmConnExtMIBObjects = _CwRpmConnExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1)
)
_CwRpmConnExt_ObjectIdentity = ObjectIdentity
cwRpmConnExt = _CwRpmConnExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1)
)
_CwRpmChanExtTable_Object = MibTable
cwRpmChanExtTable = _CwRpmChanExtTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwRpmChanExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cwRpmChanExtTable.setDescription("This table together with the 'cwAtmChanCnfgTable' support provisioning of PVC endpoints and SPVCs on an RPM. This table contains objects that are specific to RPM. This table is an augmentation to the 'cwAtmChanCnfgTable'.")
_CwRpmChanExtEntry_Object = MibTableRow
cwRpmChanExtEntry = _CwRpmChanExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwRpmChanExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwRpmChanExtEntry.setDescription("Each entry contains RPM specific parameters for a connection endpoint on an RPM.")


class _CwrChanSubInterface_Type(Unsigned32):
    """Custom type cwrChanSubInterface based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwrChanSubInterface_Type.__name__ = "Unsigned32"
_CwrChanSubInterface_Object = MibTableColumn
cwrChanSubInterface = _CwrChanSubInterface_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 1),
    _CwrChanSubInterface_Type()
)
cwrChanSubInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanSubInterface.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanSubInterface.setDescription("The RPM's backplane sub-interface for which this channel is configured. Sub-interface 0 means the switch port.")


class _CwrChanVcd_Type(Unsigned32):
    """Custom type cwrChanVcd based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwrChanVcd_Type.__name__ = "Unsigned32"
_CwrChanVcd_Object = MibTableColumn
cwrChanVcd = _CwrChanVcd_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 2),
    _CwrChanVcd_Type()
)
cwrChanVcd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrChanVcd.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanVcd.setDescription("Virtual Circuit Descriptor. A unique number which identifies a connection.")


class _CwrChanAalEncapType_Type(Integer32):
    """Custom type cwrChanAalEncapType based on Integer32"""
    defaultValue = 11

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
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("aal5ciscoPPP", 1),
          ("aal5muxAPOLLO", 2),
          ("aal5muxAPPLETALK", 3),
          ("aal5muxDECNET", 4),
          ("aal5muxIP", 5),
          ("aal5muxIPX", 6),
          ("aal5muxPPP", 7),
          ("aal5muxVINES", 8),
          ("aal5muxXNS", 9),
          ("aal5nlpid", 10),
          ("aal5snap", 11),
          ("ilmi", 12),
          ("qsaal", 13))
    )


_CwrChanAalEncapType_Type.__name__ = "Integer32"
_CwrChanAalEncapType_Object = MibTableColumn
cwrChanAalEncapType = _CwrChanAalEncapType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 3),
    _CwrChanAalEncapType_Type()
)
cwrChanAalEncapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanAalEncapType.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanAalEncapType.setDescription("ATM adaptation layer (AAL) and Encapsulation type. aal5ciscoPPP - For Cisco PPP over ATM. 'cwrChanVirtualTemplate' is required to be set for this type. aal5muxAPOLLO - For a multiplex (MUX) - type virtual circuit using the Apollo protocol. aal5muxAPPLETALK - For a MUX-type virtual circuit using the AppleTalk protocol. aal5muxDECNET - For a MUX-type virtual circuit using the DECnet protocol. aal5muxIP - For a MUX-type virtual circuit using the IP protocol. aal5muxIPX - For a MUX-type virtual circuit using the IPX protocol. aal5muxPPP - For a MUX-type virtual circuit using the PPP protocol. 'cwrChanVirtualTemplate' is required to be set for this type. aal5muxVINES - For a MUX-type virtual circuit using the VINES protocol. aal5muxXNS - For a MUX-type virtual circuit using the XNS protocol. aal5nlpid - Allows ATM interfaces to interoperate with HSSI. aal5snap - The only encapsulation supported for Inverse ARP. Logical Link Control/ Subnetwork Access Protocol (LLC/SNAP) precedes the protocol datagram. ilmi - Used to set up communication with ILMI. qsaal - A signalling type PVC used for setting up or tearing down SVCs.")


class _CwrChanVirtualTemplate_Type(Unsigned32):
    """Custom type cwrChanVirtualTemplate based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 200),
    )


_CwrChanVirtualTemplate_Type.__name__ = "Unsigned32"
_CwrChanVirtualTemplate_Object = MibTableColumn
cwrChanVirtualTemplate = _CwrChanVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 4),
    _CwrChanVirtualTemplate_Type()
)
cwrChanVirtualTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanVirtualTemplate.setDescription("This object identifies the virtual template. The non-zero value need to be specified for Cisco PPP or MUX-type PPP encapsulation (i.e. cwrChanAalEncapType = aal5ciscoPPP or aal5muxPPP). The value 0 signifies that Virtual Template is not applicable. ")


class _CwrChanInArpInterval_Type(Unsigned32):
    """Custom type cwrChanInArpInterval based on Unsigned32"""
    defaultValue = 15

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CwrChanInArpInterval_Type.__name__ = "Unsigned32"
_CwrChanInArpInterval_Object = MibTableColumn
cwrChanInArpInterval = _CwrChanInArpInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 5),
    _CwrChanInArpInterval_Type()
)
cwrChanInArpInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanInArpInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanInArpInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cwrChanInArpInterval.setDescription("This specifies how often Inverse ARP datagrams will be sent on this channel. 0 will disable the InArp for this channel. This object is only supported for aal5snap encapsulation (i.e. cwrChanAalEncapType = aal5snap).")


class _CwrChanOamLoopbkTxInterval_Type(Unsigned32):
    """Custom type cwrChanOamLoopbkTxInterval based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CwrChanOamLoopbkTxInterval_Type.__name__ = "Unsigned32"
_CwrChanOamLoopbkTxInterval_Object = MibTableColumn
cwrChanOamLoopbkTxInterval = _CwrChanOamLoopbkTxInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 6),
    _CwrChanOamLoopbkTxInterval_Type()
)
cwrChanOamLoopbkTxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanOamLoopbkTxInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanOamLoopbkTxInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrChanOamLoopbkTxInterval.setDescription("This specifies how often to generate an OAM F5 loopback cell from this channel. 0 will disable generation of OAM F5 loopback cells.")


class _CwrChanOamManage_Type(TruthValue):
    """Custom type cwrChanOamManage based on TruthValue"""
    defaultValue = 2


_CwrChanOamManage_Type.__name__ = "TruthValue"
_CwrChanOamManage_Object = MibTableColumn
cwrChanOamManage = _CwrChanOamManage_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 7),
    _CwrChanOamManage_Type()
)
cwrChanOamManage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanOamManage.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanOamManage.setDescription("This enables/disables OAM management for this channel. If set to true(1), OAM management is enabled.")


class _CwrChanOamRetryUpCount_Type(Unsigned32):
    """Custom type cwrChanOamRetryUpCount based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CwrChanOamRetryUpCount_Type.__name__ = "Unsigned32"
_CwrChanOamRetryUpCount_Object = MibTableColumn
cwrChanOamRetryUpCount = _CwrChanOamRetryUpCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 8),
    _CwrChanOamRetryUpCount_Type()
)
cwrChanOamRetryUpCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanOamRetryUpCount.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanOamRetryUpCount.setDescription("Number of consecutive end-to-end F5 OAM loopback cell responses that must be received in order to change a PVC connection state to up. This object only applies if OAM management is enabled (i.e. cwrChanOAMManage = true).")


class _CwrChanOamRetryDownCount_Type(Unsigned32):
    """Custom type cwrChanOamRetryDownCount based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CwrChanOamRetryDownCount_Type.__name__ = "Unsigned32"
_CwrChanOamRetryDownCount_Object = MibTableColumn
cwrChanOamRetryDownCount = _CwrChanOamRetryDownCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 9),
    _CwrChanOamRetryDownCount_Type()
)
cwrChanOamRetryDownCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanOamRetryDownCount.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanOamRetryDownCount.setDescription("Number of consecutive end-to-end F5 OAM loopback cell responses that are not received in order to change a PVC connection state to down. This object only applies if OAM management is enabled (i.e. cwrChanOAMManage = true).")


class _CwrChanOamRetryInterval_Type(Unsigned32):
    """Custom type cwrChanOamRetryInterval based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CwrChanOamRetryInterval_Type.__name__ = "Unsigned32"
_CwrChanOamRetryInterval_Object = MibTableColumn
cwrChanOamRetryInterval = _CwrChanOamRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 1, 1, 1, 1, 10),
    _CwrChanOamRetryInterval_Type()
)
cwrChanOamRetryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrChanOamRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cwrChanOamRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrChanOamRetryInterval.setDescription("The frequency that end-to-end F5 OAM loopback cells are transmitted when a change in UP/DOWN state of a PVC is being verified. This object only applies if OAM management is enabled (i.e. cwrChanOAMManage = true).")
_CiscoWanRpmConnExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanRpmConnExtMIBConformance = _CiscoWanRpmConnExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 2)
)
_CiscoWanRpmConnExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanRpmConnExtMIBCompliances = _CiscoWanRpmConnExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 2, 1)
)
_CiscoWanRpmConnExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanRpmConnExtMIBGroups = _CiscoWanRpmConnExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 2, 2)
)
cwAtmChanCnfgEntry.registerAugmentions(
    ("CISCO-WAN-RPM-CONN-EXT-MIB",
     "cwRpmChanExtEntry")
)
cwRpmChanExtEntry.setIndexNames(*cwAtmChanCnfgEntry.getIndexNames())

# Managed Objects groups

ciscoWanRpmConnExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 2, 2, 1)
)
ciscoWanRpmConnExtMIBGroup.setObjects(
      *(("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanSubInterface"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanVcd"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanAalEncapType"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanVirtualTemplate"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanInArpInterval"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanOamLoopbkTxInterval"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanOamManage"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanOamRetryUpCount"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanOamRetryDownCount"),
        ("CISCO-WAN-RPM-CONN-EXT-MIB", "cwrChanOamRetryInterval"))
)
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIBGroup.setDescription("Objects related to ATM connection in RPM module.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanRpmConnExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 9, 2, 1, 1)
)
ciscoWanRpmConnExtMIBCompliance.setObjects(
    ("CISCO-WAN-RPM-CONN-EXT-MIB", "ciscoWanRpmConnExtMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanRpmConnExtMIBCompliance.setDescription("The compliance statement for the Cisco MGX RPM connection management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-RPM-CONN-EXT-MIB",
    **{"ciscoWanRpmConnExtMIB": ciscoWanRpmConnExtMIB,
       "cwRpmConnExtMIBObjects": cwRpmConnExtMIBObjects,
       "cwRpmConnExt": cwRpmConnExt,
       "cwRpmChanExtTable": cwRpmChanExtTable,
       "cwRpmChanExtEntry": cwRpmChanExtEntry,
       "cwrChanSubInterface": cwrChanSubInterface,
       "cwrChanVcd": cwrChanVcd,
       "cwrChanAalEncapType": cwrChanAalEncapType,
       "cwrChanVirtualTemplate": cwrChanVirtualTemplate,
       "cwrChanInArpInterval": cwrChanInArpInterval,
       "cwrChanOamLoopbkTxInterval": cwrChanOamLoopbkTxInterval,
       "cwrChanOamManage": cwrChanOamManage,
       "cwrChanOamRetryUpCount": cwrChanOamRetryUpCount,
       "cwrChanOamRetryDownCount": cwrChanOamRetryDownCount,
       "cwrChanOamRetryInterval": cwrChanOamRetryInterval,
       "ciscoWanRpmConnExtMIBConformance": ciscoWanRpmConnExtMIBConformance,
       "ciscoWanRpmConnExtMIBCompliances": ciscoWanRpmConnExtMIBCompliances,
       "ciscoWanRpmConnExtMIBCompliance": ciscoWanRpmConnExtMIBCompliance,
       "ciscoWanRpmConnExtMIBGroups": ciscoWanRpmConnExtMIBGroups,
       "ciscoWanRpmConnExtMIBGroup": ciscoWanRpmConnExtMIBGroup}
)
