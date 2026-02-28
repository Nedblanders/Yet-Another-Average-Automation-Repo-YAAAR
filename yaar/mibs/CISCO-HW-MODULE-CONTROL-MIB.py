# SNMP MIB module (CISCO-HW-MODULE-CONTROL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HW-MODULE-CONTROL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:18 2026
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

(CiscoInterfaceIndexList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInterfaceIndexList")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoHwModuleControlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714)
)
if mibBuilder.loadTexts:
    ciscoHwModuleControlMIB.setRevisions(
        ("2010-08-09 00:00",
         "2009-11-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoHwModuleControlMIB.setLastUpdated("201008090000Z")
if mibBuilder.loadTexts:
    ciscoHwModuleControlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHwModuleControlMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoHwModuleControlMIB.setDescription("The MIB module providing configuration and control information for management of hardware modules and components on Cisco devices. The following features are managed: bandwidth oversubscription, clearing of HoL(Head of Line) blocking, etc. Bandwidth oversubscription: a group of ports are said to be operating in bandwidth oversubscription mode if the amount of internal forwarding fabric bandwidth allocated to the group of ports on a switching or routing device is less than the aggregate maximum connection speeds of these ports. Clearing of HoL blocking: refers to the process in which if any port of a port group receives a pause frame from the remote side, it will block packet transmission on all ports of the port group till a packet is delivered to the flow controlled port. If the clearing of HoL blocking feature is disabled, the device will drop packets destined for the jammed ports and continue delivering packets for the other ports.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoHwModuleControlMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoHwModuleControlMIBNotifs = _CiscoHwModuleControlMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 0)
)
_CiscoHwModuleControlMIBObjects_ObjectIdentity = ObjectIdentity
ciscoHwModuleControlMIBObjects = _CiscoHwModuleControlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1)
)
_ChmcOversubscription_ObjectIdentity = ObjectIdentity
chmcOversubscription = _ChmcOversubscription_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1)
)
_ChmcOversubModuleTable_Object = MibTable
chmcOversubModuleTable = _ChmcOversubModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 1)
)
if mibBuilder.loadTexts:
    chmcOversubModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubModuleTable.setDescription("Contains information for managing bandwidth oversubscription feature for physical modules capable of providing such feature.")
_ChmcOversubModuleEntry_Object = MibTableRow
chmcOversubModuleEntry = _ChmcOversubModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 1, 1)
)
chmcOversubModuleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    chmcOversubModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubModuleEntry.setDescription("Each entry provides management information for a specific physical module as indicated by the value of entPhysicalIndex, which is capable of providing bandwidth oversubscription feature.")


class _ChmcOversubModuleCapabilities_Type(Bits):
    """Custom type chmcOversubModuleCapabilities based on Bits"""
    namedValues = NamedValues(
        *(("oversubConfigModuleLevel", 0),
          ("oversubConfigPortGroupLevel", 1),
          ("clearblockConfigPortGroupLevel", 2))
    )

_ChmcOversubModuleCapabilities_Type.__name__ = "Bits"
_ChmcOversubModuleCapabilities_Object = MibTableColumn
chmcOversubModuleCapabilities = _ChmcOversubModuleCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 1, 1, 1),
    _ChmcOversubModuleCapabilities_Type()
)
chmcOversubModuleCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    chmcOversubModuleCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubModuleCapabilities.setDescription("Indicates the attributes of this module with respective to the bandwidth oversubscription feature. oversubConfigModuleLevel(0) - This bit is set if configuration of bandwidth oversubscription is supported at module level. oversubConfigPortGroupLevel(1) - This bit is set if configuration of bandwidth oversubscription is supported at port group level. clearblockConfigPortGroupLevel(2) - This bit is set if configuration of clearing of HoL blocking is supported at port group level.")


class _ChmcOversubModOversubStatus_Type(Integer32):
    """Custom type chmcOversubModOversubStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabledOnAllPortGroups", 1),
          ("disabledOnAllPortGroups", 2),
          ("portGroupSpecific", 3))
    )


_ChmcOversubModOversubStatus_Type.__name__ = "Integer32"
_ChmcOversubModOversubStatus_Object = MibTableColumn
chmcOversubModOversubStatus = _ChmcOversubModOversubStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 1, 1, 2),
    _ChmcOversubModOversubStatus_Type()
)
chmcOversubModOversubStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    chmcOversubModOversubStatus.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubModOversubStatus.setDescription("Specifies the state of the bandwidth oversubscription feature for this module. enabledOnAllPortGroups -- the bandwidth oversubscription feature is enabled on all port groups of this module. disabledOnAllPortGroups -- the bandwidth oversubscription feature is disabled on all port groups of this module. portGroupSpecific -- the bandwidth oversubscription feature is enabled on some port groups of this module while being disabled at the remaining port groups of this module. This value is a read-only value and can not be set on any instance of this object. This object will only be configurable when the instance value of chmcOversubModuleCapabilities of this entry has the 'oversubConfigModuleLevel' bit set to 1.")
_ChmcOversubPortGroupTable_Object = MibTable
chmcOversubPortGroupTable = _ChmcOversubPortGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2)
)
if mibBuilder.loadTexts:
    chmcOversubPortGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGroupTable.setDescription("Contains information for managing bandwidth oversubscription and clearing of HoL blocking features for port groups of the physical modules capable of providing bandwidth oversubscription feature.")
_ChmcOversubPortGroupEntry_Object = MibTableRow
chmcOversubPortGroupEntry = _ChmcOversubPortGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2, 1)
)
chmcOversubPortGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubPortGrpIndex"),
)
if mibBuilder.loadTexts:
    chmcOversubPortGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGroupEntry.setDescription("Each entry contains management information for a specific port group on a specific physical module as indicated by the value of entPhysicalIndex, which is capable of providing bandwidth oversubscription feature.")


class _ChmcOversubPortGrpIndex_Type(Unsigned32):
    """Custom type chmcOversubPortGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_ChmcOversubPortGrpIndex_Type.__name__ = "Unsigned32"
_ChmcOversubPortGrpIndex_Object = MibTableColumn
chmcOversubPortGrpIndex = _ChmcOversubPortGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2, 1, 1),
    _ChmcOversubPortGrpIndex_Type()
)
chmcOversubPortGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    chmcOversubPortGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGrpIndex.setDescription("A unique value assigned to a specific port group on a module.")
_ChmcOversubPortGrpIfIndexList_Type = CiscoInterfaceIndexList
_ChmcOversubPortGrpIfIndexList_Object = MibTableColumn
chmcOversubPortGrpIfIndexList = _ChmcOversubPortGrpIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2, 1, 2),
    _ChmcOversubPortGrpIfIndexList_Type()
)
chmcOversubPortGrpIfIndexList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    chmcOversubPortGrpIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGrpIfIndexList.setDescription("Contains ifIndex values for the list of the ports in the port group.")


class _ChmcOversubPortGrpOversubStatus_Type(Integer32):
    """Custom type chmcOversubPortGrpOversubStatus based on Integer32"""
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
          ("enabled", 2),
          ("disabled", 3))
    )


_ChmcOversubPortGrpOversubStatus_Type.__name__ = "Integer32"
_ChmcOversubPortGrpOversubStatus_Object = MibTableColumn
chmcOversubPortGrpOversubStatus = _ChmcOversubPortGrpOversubStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2, 1, 3),
    _ChmcOversubPortGrpOversubStatus_Type()
)
chmcOversubPortGrpOversubStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    chmcOversubPortGrpOversubStatus.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGrpOversubStatus.setDescription("Specifies the state of the bandwidth oversubscription feature on this port group. other - none of the following. This value is a read-only value and can not be set on any instance of this object. enabled - this port group is enabled to operate in bandwidth oversubscription mode. disabled - this port group is disabled to operate in bandwidth oversubscription mode. The first port indicated by the first four bytes of the value of chmcOversubPortGrpIfIndexList of this port group will keep its administrative status and the remaining ports of this port group will be administratively shut down. This object will only be configurable when the instance value of chmcOversubModuleCapabilities for the corresponding module has the 'oversubConfigPortGroupLevel' bit set to 1.")


class _ChmcOversubPortGrpClearBlkStatus_Type(Integer32):
    """Custom type chmcOversubPortGrpClearBlkStatus based on Integer32"""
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
          ("enabled", 2),
          ("disabled", 3))
    )


_ChmcOversubPortGrpClearBlkStatus_Type.__name__ = "Integer32"
_ChmcOversubPortGrpClearBlkStatus_Object = MibTableColumn
chmcOversubPortGrpClearBlkStatus = _ChmcOversubPortGrpClearBlkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 1, 2, 1, 4),
    _ChmcOversubPortGrpClearBlkStatus_Type()
)
chmcOversubPortGrpClearBlkStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    chmcOversubPortGrpClearBlkStatus.setStatus("current")
if mibBuilder.loadTexts:
    chmcOversubPortGrpClearBlkStatus.setDescription("Specifies the state of the clearing of HoL blocking feature on this port group. other - none of the following. This value is a read-only value and can not be set on any instance of this object. enabled - the clearing of HoL blocking feature is enabled. disabled - the clearing of HoL blocking feature is disabled. This object will only take effect when the instance value of chmcOversubPortGrpOversubStatus of this entry is 'enabled'. This object will only be configurable when the instance value of chmcOversubPortGrpOversubStatus of this entry is 'enabled' and the instance value of chmcOversubModuleCapabilities for the corresponding module has the 'clearblockConfigPortGroupLevel' bit set to 1.")
_ChmcOperationalMode_ObjectIdentity = ObjectIdentity
chmcOperationalMode = _ChmcOperationalMode_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2)
)
_ChmcOperModePortGroupTable_Object = MibTable
chmcOperModePortGroupTable = _ChmcOperModePortGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2, 1)
)
if mibBuilder.loadTexts:
    chmcOperModePortGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    chmcOperModePortGroupTable.setDescription("Contains information for managing operational mode features for port groups of the physical modules capable of providing operational mode configuration.")
_ChmcOperModePortGroupEntry_Object = MibTableRow
chmcOperModePortGroupEntry = _ChmcOperModePortGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2, 1, 1)
)
chmcOperModePortGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-HW-MODULE-CONTROL-MIB", "chmcOperModePortGrpIndex"),
)
if mibBuilder.loadTexts:
    chmcOperModePortGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    chmcOperModePortGroupEntry.setDescription("Each entry contains operational mode information for a specific port group on a specific physical module as indicated by the value of entPhysicalIndex, which is capable of providing operational mode configuration.")


class _ChmcOperModePortGrpIndex_Type(Unsigned32):
    """Custom type chmcOperModePortGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_ChmcOperModePortGrpIndex_Type.__name__ = "Unsigned32"
_ChmcOperModePortGrpIndex_Object = MibTableColumn
chmcOperModePortGrpIndex = _ChmcOperModePortGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2, 1, 1, 1),
    _ChmcOperModePortGrpIndex_Type()
)
chmcOperModePortGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    chmcOperModePortGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    chmcOperModePortGrpIndex.setDescription("A unique value assigned to a specific port group on a module.")


class _ChmcOperModePortGrpOperMode_Type(Integer32):
    """Custom type chmcOperModePortGrpOperMode based on Integer32"""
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
          ("tenGigabitEthernet", 2),
          ("fortyGigabitEthernet", 3))
    )


_ChmcOperModePortGrpOperMode_Type.__name__ = "Integer32"
_ChmcOperModePortGrpOperMode_Object = MibTableColumn
chmcOperModePortGrpOperMode = _ChmcOperModePortGrpOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2, 1, 1, 2),
    _ChmcOperModePortGrpOperMode_Type()
)
chmcOperModePortGrpOperMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    chmcOperModePortGrpOperMode.setStatus("current")
if mibBuilder.loadTexts:
    chmcOperModePortGrpOperMode.setDescription("Specifies the operational mode of the port group. other - none of the following. This value is a read-only value and can not be set on any instance of this object. tenGigabitEthernet - this port group is operated with 10 Gigibit Ethernet port mode. forthGigabitEthernet - this port group is operated with 40 Gigabit Ethernet port mode. Modification on the instance value of this object may cause the corresponding module to be reset.")
_ChmcOperModePortGrpIfIndexList_Type = CiscoInterfaceIndexList
_ChmcOperModePortGrpIfIndexList_Object = MibTableColumn
chmcOperModePortGrpIfIndexList = _ChmcOperModePortGrpIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 1, 2, 1, 1, 3),
    _ChmcOperModePortGrpIfIndexList_Type()
)
chmcOperModePortGrpIfIndexList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    chmcOperModePortGrpIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    chmcOperModePortGrpIfIndexList.setDescription("Contains ifIndex values for the list of the ports in the port group. The instance value of this object may be changed after modification on the corresponding instance value of chmcOperModePortGrpOperMode.")
_CiscoHwModuleControlMIBConform_ObjectIdentity = ObjectIdentity
ciscoHwModuleControlMIBConform = _CiscoHwModuleControlMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2)
)
_ChmcHwModuleControlMIBCompliances_ObjectIdentity = ObjectIdentity
chmcHwModuleControlMIBCompliances = _ChmcHwModuleControlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 1)
)
_ChmcHwModuleControlMIBGroups_ObjectIdentity = ObjectIdentity
chmcHwModuleControlMIBGroups = _ChmcHwModuleControlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 2)
)

# Managed Objects groups

ciscoHmcMIBOversubBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 2, 1)
)
ciscoHmcMIBOversubBaseGroup.setObjects(
      *(("CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubModuleCapabilities"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubModOversubStatus"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubPortGrpIfIndexList"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubPortGrpOversubStatus"))
)
if mibBuilder.loadTexts:
    ciscoHmcMIBOversubBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHmcMIBOversubBaseGroup.setDescription("A collection of objects providing information about the bandwidth oversubscription and/or clearing of HoL blocking features for hardware modules capable of providing such features.")

ciscoHmcMIBOversubPgClearBlkGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 2, 2)
)
ciscoHmcMIBOversubPgClearBlkGrp.setObjects(
    ("CISCO-HW-MODULE-CONTROL-MIB", "chmcOversubPortGrpClearBlkStatus")
)
if mibBuilder.loadTexts:
    ciscoHmcMIBOversubPgClearBlkGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHmcMIBOversubPgClearBlkGrp.setDescription("A collection of objects describing the clearing of HoL blocking support at port group level for each hardware module capable of providing such feature.")

ciscoHmcMIBOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 2, 3)
)
ciscoHmcMIBOperModeGroup.setObjects(
      *(("CISCO-HW-MODULE-CONTROL-MIB", "chmcOperModePortGrpOperMode"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "chmcOperModePortGrpIfIndexList"))
)
if mibBuilder.loadTexts:
    ciscoHmcMIBOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHmcMIBOperModeGroup.setDescription("A collection of objects providing the operational mode information at port group level for each physical module capable of providing such feature.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

chmcHwModuleControlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 1, 1)
)
chmcHwModuleControlMIBCompliance.setObjects(
      *(("CISCO-HW-MODULE-CONTROL-MIB", "ciscoHmcMIBOversubBaseGroup"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "ciscoHmcMIBOversubPgClearBlkGrp"))
)
if mibBuilder.loadTexts:
    chmcHwModuleControlMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chmcHwModuleControlMIBCompliance.setDescription("The compliance statement for CISCO-HW-MODULE-CONTROL-MIB.")

chmcHwModuleControlMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 714, 2, 1, 2)
)
chmcHwModuleControlMIBCompliance1.setObjects(
      *(("CISCO-HW-MODULE-CONTROL-MIB", "ciscoHmcMIBOversubBaseGroup"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "ciscoHmcMIBOversubPgClearBlkGrp"),
        ("CISCO-HW-MODULE-CONTROL-MIB", "ciscoHmcMIBOperModeGroup"))
)
if mibBuilder.loadTexts:
    chmcHwModuleControlMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chmcHwModuleControlMIBCompliance1.setDescription("The compliance statement for CISCO-HW-MODULE-CONTROL-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HW-MODULE-CONTROL-MIB",
    **{"ciscoHwModuleControlMIB": ciscoHwModuleControlMIB,
       "ciscoHwModuleControlMIBNotifs": ciscoHwModuleControlMIBNotifs,
       "ciscoHwModuleControlMIBObjects": ciscoHwModuleControlMIBObjects,
       "chmcOversubscription": chmcOversubscription,
       "chmcOversubModuleTable": chmcOversubModuleTable,
       "chmcOversubModuleEntry": chmcOversubModuleEntry,
       "chmcOversubModuleCapabilities": chmcOversubModuleCapabilities,
       "chmcOversubModOversubStatus": chmcOversubModOversubStatus,
       "chmcOversubPortGroupTable": chmcOversubPortGroupTable,
       "chmcOversubPortGroupEntry": chmcOversubPortGroupEntry,
       "chmcOversubPortGrpIndex": chmcOversubPortGrpIndex,
       "chmcOversubPortGrpIfIndexList": chmcOversubPortGrpIfIndexList,
       "chmcOversubPortGrpOversubStatus": chmcOversubPortGrpOversubStatus,
       "chmcOversubPortGrpClearBlkStatus": chmcOversubPortGrpClearBlkStatus,
       "chmcOperationalMode": chmcOperationalMode,
       "chmcOperModePortGroupTable": chmcOperModePortGroupTable,
       "chmcOperModePortGroupEntry": chmcOperModePortGroupEntry,
       "chmcOperModePortGrpIndex": chmcOperModePortGrpIndex,
       "chmcOperModePortGrpOperMode": chmcOperModePortGrpOperMode,
       "chmcOperModePortGrpIfIndexList": chmcOperModePortGrpIfIndexList,
       "ciscoHwModuleControlMIBConform": ciscoHwModuleControlMIBConform,
       "chmcHwModuleControlMIBCompliances": chmcHwModuleControlMIBCompliances,
       "chmcHwModuleControlMIBCompliance": chmcHwModuleControlMIBCompliance,
       "chmcHwModuleControlMIBCompliance1": chmcHwModuleControlMIBCompliance1,
       "chmcHwModuleControlMIBGroups": chmcHwModuleControlMIBGroups,
       "ciscoHmcMIBOversubBaseGroup": ciscoHmcMIBOversubBaseGroup,
       "ciscoHmcMIBOversubPgClearBlkGrp": ciscoHmcMIBOversubPgClearBlkGrp,
       "ciscoHmcMIBOperModeGroup": ciscoHmcMIBOperModeGroup}
)
