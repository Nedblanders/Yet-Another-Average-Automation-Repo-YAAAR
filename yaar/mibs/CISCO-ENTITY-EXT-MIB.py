# SNMP MIB module (CISCO-ENTITY-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:22 2026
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

(Unsigned64,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned64")

(entPhysicalContainedIn,
 entPhysicalDescr,
 entPhysicalEntry,
 entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalContainedIn",
    "entPhysicalDescr",
    "entPhysicalEntry",
    "entPhysicalIndex",
    "entPhysicalName")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoEntityExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195)
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIB.setRevisions(
        ("2018-04-04 00:00",
         "2015-04-17 00:00",
         "2014-09-12 00:00",
         "2014-03-27 00:00",
         "2013-08-06 00:00",
         "2013-08-05 00:00",
         "2008-11-24 00:00",
         "2004-07-06 00:00",
         "2004-03-03 00:00",
         "2004-01-26 00:00",
         "2003-08-24 00:00",
         "2001-05-17 00:00",
         "2001-04-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIB.setLastUpdated("201804040000Z")
if mibBuilder.loadTexts:
    ciscoEntityExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityExtMIB.setDescription("This MIB is an extension of the ENTITY-MIB specified in RFC2737. This MIB module contains Cisco-defined extensions to the entityPhysicalTable to represent information related to entities of class module(entPhysicalClass = 'module') which have a Processor. A processor module is defined as a physical entity that has a CPU, RAM and NVRAM so that it can independently - load a bootable image - save configuration. This module is the entry point for external applications like SNMP Manager, CLI, FTP etc. Line card is an interface card with at least a Processor and RAM. This might be referred to as Service Module in some cisco products. A configuration register is a 16 bit software register. The configuration register is mainly used to check for instructions on where to find the Cisco Operating System software. Some other functions of configuration register are: - To select a boot source and default boot filename. - To enable or disable the Break function. - To control broadcast addresses. - To set the console terminal baud rate. - To load operating software from Flash memory. - To allow us to manually boot the system using the boot command at the bootstrap program prompt. Booting is the process of initializing the hardware and starting the Operating System.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ConfigRegisterValue(TextualConvention, OctetString):
    status = "current"
    displayHint = "2x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2

    if mibBuilder.loadTexts:
        description = "An Integer containing the value of config register. The definition of individual bits from right to left when set are as follows: 00 to 03 Boot Fields(Refer below for explanation). 04 to 05 Not Used. 06 Causes system software to ignore the contents of NVRAM. 07 Enable the original equipment manufacturer (OEM) bit. 08 The Break function is disabled. 09 Not used. 10 Broadcast based on 0.0.0.0 IP address. 11 to 12 Defines the console baud rate as below: Bits 11 & 12 unset: 9600 baud(default), Bit 11 set & 12 unset: 4800 baud, Bit 11 unset & 12 set: 1200 baud, Bit 11 set & 12 set: 2400 baud 13 Boots default Flash software if network boot fails. 14 IP broadcasts do not have network numbers. 15 Enables diagnostic messages and ignores the contents of NVRAM. Meanings for different values of Boot Fields (Bits 00 to 03) are explained below: Value(in hex) Description ------------ ----------- 00 On powerup or reload, the system remains at the ROM monitor prompt (rommon>), awaiting a user command to boot the system manually by means of the rommon boot command. 01 On powerup or reload, the system loads the system image found in onboard Flash memory. 02 to On powerup or reload, the system loads 0F the system image specified by ceExtSysBootImageList. It tries to boot the image in the order in which the image names are entered in ceExtSysBootImageList. If it cannot boot any image in the ceExtSysBootImageList, it stays in ROM monitor mode."


class BootImageList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This contains a list of boot images, each separated by the ';' (semi-colon) character. The following provides a syntax for parsing a single boot image list item. <device>:[filename] | <URL> <device> can be (but not limited to): flash, bootflash, slot0, rom, C The transfer protocol used in the <URL> can be (but not limited to): tftp, ftp, rcp, mop. The following is en example containing two boot image names: disk0:c7100-ik2s-mz;tftp://dirt/c7100-ik2s-mz If the filename is not specified, then the first file on the <device> will be used. If the last two characters in the returned value are ';+' this indicates that additional boot image items are configured on the device but can not be returned because the maximum string size limitation would be exceeded. For example: disk0:image1;disk0:image2;+"


# MIB Managed Objects in the order of their OIDs

_CiscoEntityExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityExtMIBObjects = _CiscoEntityExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1)
)
_CeExtPhysicalProcessorTable_Object = MibTable
ceExtPhysicalProcessorTable = _CeExtPhysicalProcessorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1)
)
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorTable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorTable.setReference("RFC2737: Section 2.12.1")
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorTable.setDescription("The ceExtPhysicalProcessorTable extends the ENTITY-MIB entPhysicalTable for modules (Non FRUs(Field Replacable Units) or FRUs).")
_CeExtPhysicalProcessorEntry_Object = MibTableRow
ceExtPhysicalProcessorEntry = _CeExtPhysicalProcessorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1)
)
ceExtPhysicalProcessorEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorEntry.setDescription("A ceExtPhysicalProcessorTable entry extends a corresponding entPhysicalTable entry of class module(entPhysicalClass = 'module'). A processor module or line card which has a processor will have an entry in this table. A processor module or line card having multiple processors and is a SMP(Symmetric multi processor) system will have only one entry corresponding to all the processors since the resources defined below are shared. A processor module or line card having multiple processors and is not an SMP system would register the processors as separate entities. Entries are created by the agent at the system power-up or module insertion. Entries are removed when the module is reset or removed.")
_CeExtProcessorRam_Type = Unsigned32
_CeExtProcessorRam_Object = MibTableColumn
ceExtProcessorRam = _CeExtProcessorRam_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 1),
    _CeExtProcessorRam_Type()
)
ceExtProcessorRam.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtProcessorRam.setStatus("current")
if mibBuilder.loadTexts:
    ceExtProcessorRam.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtProcessorRam.setDescription("Total number of bytes of RAM available on the Processor.")
_CeExtNVRAMSize_Type = Unsigned32
_CeExtNVRAMSize_Object = MibTableColumn
ceExtNVRAMSize = _CeExtNVRAMSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 2),
    _CeExtNVRAMSize_Type()
)
ceExtNVRAMSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtNVRAMSize.setStatus("current")
if mibBuilder.loadTexts:
    ceExtNVRAMSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtNVRAMSize.setDescription("Total number of bytes of NVRAM in the entity. A value of 0 for this object means the entity does not support NVRAM or NVRAM information is not available.")
_CeExtNVRAMUsed_Type = Unsigned32
_CeExtNVRAMUsed_Object = MibTableColumn
ceExtNVRAMUsed = _CeExtNVRAMUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 3),
    _CeExtNVRAMUsed_Type()
)
ceExtNVRAMUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtNVRAMUsed.setStatus("current")
if mibBuilder.loadTexts:
    ceExtNVRAMUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtNVRAMUsed.setDescription("Number of bytes of NVRAM in use. This object is irrelevant if ceExtNVRAMSize is 0.")
_CeExtProcessorRamOverflow_Type = Unsigned32
_CeExtProcessorRamOverflow_Object = MibTableColumn
ceExtProcessorRamOverflow = _CeExtProcessorRamOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 4),
    _CeExtProcessorRamOverflow_Type()
)
ceExtProcessorRamOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtProcessorRamOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ceExtProcessorRamOverflow.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtProcessorRamOverflow.setDescription("This object represents the upper 32-bit of ceExtProcessorRam. This object needs to be supported only if the available RAM bytes exceeds 32-bit, otherwise this object value would be set to 0.")
_CeExtHCProcessorRam_Type = Unsigned64
_CeExtHCProcessorRam_Object = MibTableColumn
ceExtHCProcessorRam = _CeExtHCProcessorRam_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 5),
    _CeExtHCProcessorRam_Type()
)
ceExtHCProcessorRam.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtHCProcessorRam.setStatus("current")
if mibBuilder.loadTexts:
    ceExtHCProcessorRam.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtHCProcessorRam.setDescription("This object represents the total number of bytes of RAM available on the Processor. This object is a 64-bit version of ceExtProcessorRam.")
_CeExtNVRAMSizeOverflow_Type = Unsigned32
_CeExtNVRAMSizeOverflow_Object = MibTableColumn
ceExtNVRAMSizeOverflow = _CeExtNVRAMSizeOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 6),
    _CeExtNVRAMSizeOverflow_Type()
)
ceExtNVRAMSizeOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtNVRAMSizeOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ceExtNVRAMSizeOverflow.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtNVRAMSizeOverflow.setDescription("This object represents the upper 32-bit of ceExtNVRAMSize. This object needs to be supported only if the available NVRAM bytes exceeds 32-bit, otherwise this object value would be set to 0.")
_CeExtHCNVRAMSize_Type = Unsigned64
_CeExtHCNVRAMSize_Object = MibTableColumn
ceExtHCNVRAMSize = _CeExtHCNVRAMSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 7),
    _CeExtHCNVRAMSize_Type()
)
ceExtHCNVRAMSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtHCNVRAMSize.setStatus("current")
if mibBuilder.loadTexts:
    ceExtHCNVRAMSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtHCNVRAMSize.setDescription("This object represents the total number of bytes of NVRAM available on the Processor. This object is a 64-bit version of ceExtNVRAMSize.")
_CeExtNVRAMUsedOverflow_Type = Unsigned32
_CeExtNVRAMUsedOverflow_Object = MibTableColumn
ceExtNVRAMUsedOverflow = _CeExtNVRAMUsedOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 8),
    _CeExtNVRAMUsedOverflow_Type()
)
ceExtNVRAMUsedOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtNVRAMUsedOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ceExtNVRAMUsedOverflow.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtNVRAMUsedOverflow.setDescription("This object represents the upper 32-bit of ceExtNVRAMUsed. This object needs to be supported only if the used NVRAM bytes exceeds 32-bit, otherwise this object value would be set to 0.")
_CeExtHCNVRAMUsed_Type = Unsigned64
_CeExtHCNVRAMUsed_Object = MibTableColumn
ceExtHCNVRAMUsed = _CeExtHCNVRAMUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 1, 1, 9),
    _CeExtHCNVRAMUsed_Type()
)
ceExtHCNVRAMUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtHCNVRAMUsed.setStatus("current")
if mibBuilder.loadTexts:
    ceExtHCNVRAMUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ceExtHCNVRAMUsed.setDescription("This object represents the number of bytes of NVRAM used on the Processor. This object is a 64-bit version of ceExtHCNVRAMUsed.")
_CeExtConfigRegTable_Object = MibTable
ceExtConfigRegTable = _CeExtConfigRegTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2)
)
if mibBuilder.loadTexts:
    ceExtConfigRegTable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtConfigRegTable.setReference("RFC2737: Section 2.12.1")
if mibBuilder.loadTexts:
    ceExtConfigRegTable.setDescription("The ceExtConfigRegTable extends the ENTITY-MIB entPhysicalTable.")
_CeExtConfigRegEntry_Object = MibTableRow
ceExtConfigRegEntry = _CeExtConfigRegEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2, 1)
)
ceExtConfigRegEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceExtConfigRegEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceExtConfigRegEntry.setDescription("A ceExtConfigRegTable entry extends a corresponding entPhysicalTable entry of class module which has a configuration register. Entries are created by the agent at the system power-up or module insertion. Entries are removed when the module is reset or removed.")
_CeExtConfigRegister_Type = ConfigRegisterValue
_CeExtConfigRegister_Object = MibTableColumn
ceExtConfigRegister = _CeExtConfigRegister_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2, 1, 1),
    _CeExtConfigRegister_Type()
)
ceExtConfigRegister.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtConfigRegister.setStatus("current")
if mibBuilder.loadTexts:
    ceExtConfigRegister.setDescription("The value of configuration register with which the processor module booted.")
_CeExtConfigRegNext_Type = ConfigRegisterValue
_CeExtConfigRegNext_Object = MibTableColumn
ceExtConfigRegNext = _CeExtConfigRegNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2, 1, 2),
    _CeExtConfigRegNext_Type()
)
ceExtConfigRegNext.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceExtConfigRegNext.setStatus("current")
if mibBuilder.loadTexts:
    ceExtConfigRegNext.setDescription("The value of configuration register in the processor module at next reboot. Just after the reboot this has the same value as ceExtConfigRegister.")


class _CeExtSysBootImageList_Type(BootImageList):
    """Custom type ceExtSysBootImageList based on BootImageList"""
    defaultValue = OctetString("")


_CeExtSysBootImageList_Type.__name__ = "BootImageList"
_CeExtSysBootImageList_Object = MibTableColumn
ceExtSysBootImageList = _CeExtSysBootImageList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2, 1, 3),
    _CeExtSysBootImageList_Type()
)
ceExtSysBootImageList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceExtSysBootImageList.setStatus("current")
if mibBuilder.loadTexts:
    ceExtSysBootImageList.setDescription("The list of system boot images which can be used for booting.")


class _CeExtKickstartImageList_Type(BootImageList):
    """Custom type ceExtKickstartImageList based on BootImageList"""
    defaultValue = OctetString("")


_CeExtKickstartImageList_Type.__name__ = "BootImageList"
_CeExtKickstartImageList_Object = MibTableColumn
ceExtKickstartImageList = _CeExtKickstartImageList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 2, 1, 4),
    _CeExtKickstartImageList_Type()
)
ceExtKickstartImageList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceExtKickstartImageList.setStatus("current")
if mibBuilder.loadTexts:
    ceExtKickstartImageList.setDescription("The list of system kickstart images which can be used for booting.")
_CeExtEntityLEDTable_Object = MibTable
ceExtEntityLEDTable = _CeExtEntityLEDTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 3)
)
if mibBuilder.loadTexts:
    ceExtEntityLEDTable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntityLEDTable.setDescription("A table containing information of LED on an entity.")
_CeExtEntityLEDEntry_Object = MibTableRow
ceExtEntityLEDEntry = _CeExtEntityLEDEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 3, 1)
)
ceExtEntityLEDEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-EXT-MIB", "ceExtEntityLEDType"),
)
if mibBuilder.loadTexts:
    ceExtEntityLEDEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntityLEDEntry.setDescription("An entry (conceptual row) in the ceExtEntityLEDTable, containing information about an LED on an entity, identified by entPhysicalIndex.")


class _CeExtEntityLEDType_Type(Integer32):
    """Custom type ceExtEntityLEDType based on Integer32"""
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
        *(("status", 1),
          ("system", 2),
          ("active", 3),
          ("power", 4),
          ("battery", 5))
    )


_CeExtEntityLEDType_Type.__name__ = "Integer32"
_CeExtEntityLEDType_Object = MibTableColumn
ceExtEntityLEDType = _CeExtEntityLEDType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 3, 1, 1),
    _CeExtEntityLEDType_Type()
)
ceExtEntityLEDType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceExtEntityLEDType.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntityLEDType.setReference("Cisco MDS 9500 Series Hardware Installation Guide, Product Overview.")
if mibBuilder.loadTexts:
    ceExtEntityLEDType.setDescription("The type of LED on this entity. 'status' - indicates the entity status. 'system' - indicates the overall system status. 'active' - the redundancy status of a module, for e.g. supervisor module. 'power' - indicates sufficient power availability for all modules. 'battery'- indicates the battery status.")


class _CeExtEntityLEDColor_Type(Integer32):
    """Custom type ceExtEntityLEDColor based on Integer32"""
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
        *(("off", 1),
          ("green", 2),
          ("amber", 3),
          ("red", 4))
    )


_CeExtEntityLEDColor_Type.__name__ = "Integer32"
_CeExtEntityLEDColor_Object = MibTableColumn
ceExtEntityLEDColor = _CeExtEntityLEDColor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 3, 1, 2),
    _CeExtEntityLEDColor_Type()
)
ceExtEntityLEDColor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtEntityLEDColor.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntityLEDColor.setReference("Cisco MDS 9500 Series Multilayer Switches, Product Overview.")
if mibBuilder.loadTexts:
    ceExtEntityLEDColor.setDescription("The color of the LED.")
_CeExtEntPhysicalTable_Object = MibTable
ceExtEntPhysicalTable = _CeExtEntPhysicalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 4)
)
if mibBuilder.loadTexts:
    ceExtEntPhysicalTable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntPhysicalTable.setReference("RFC2737: Section 2.12.1")
if mibBuilder.loadTexts:
    ceExtEntPhysicalTable.setDescription("This table contains additional information about a particular physical entity. This table augments the 'entPhysicalTable' of the ENTITY-MIB.")
_CeExtEntPhysicalEntry_Object = MibTableRow
ceExtEntPhysicalEntry = _CeExtEntPhysicalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ceExtEntPhysicalEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntPhysicalEntry.setDescription("An entry (conceptual row) in the 'ceExtEntPhysicalTable', containing additional information about a physical entity, identified by 'entPhysicalIndex'.")


class _CeEntPhysicalSecondSerialNum_Type(SnmpAdminString):
    """Custom type ceEntPhysicalSecondSerialNum based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CeEntPhysicalSecondSerialNum_Type.__name__ = "SnmpAdminString"
_CeEntPhysicalSecondSerialNum_Object = MibTableColumn
ceEntPhysicalSecondSerialNum = _CeEntPhysicalSecondSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 4, 1, 1),
    _CeEntPhysicalSecondSerialNum_Type()
)
ceEntPhysicalSecondSerialNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceEntPhysicalSecondSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    ceEntPhysicalSecondSerialNum.setDescription("This object represents the vendor-specific second serial number string for the physical entity. The first serial number string of the physical entity is represented in the value of corresponding instance of the 'entPhysicalSerialNum' object. On the first instantiation of an physical entity, the value of this object is the correct vendor-assigned second serial number, if this information is available to the agent. If the second serial number is unknown or non-existent, then the value of this object will be a zero-length string instead. Note that implementations which can correctly identify the second serial numbers of all installed physical entities do not need to provide write access to this object. Agents which cannot provide non-volatile storage for the second serial number strings are not required to implement write access for this object. Not every physical component will have a serial number, or even need one. Physical entities for which the associated value of the entPhysicalIsFRU object is equal to 'false(2)' (e.g., the repeater ports within a repeater module), do not need their own unique serial number. An agent does not have to provide write access for such entities, and may return a zero-length string. If write access is implemented for an instance of 'ceEntPhysicalSecondSerialNum', and a value is written into the instance, the agent must retain the supplied value in the 'ceEntPhysicalSecondSerialNum' instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re- initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")
_CeExtNotificationControlObjects_ObjectIdentity = ObjectIdentity
ceExtNotificationControlObjects = _CeExtNotificationControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 5)
)


class _CeExtEntDoorNotifEnable_Type(TruthValue):
    """Custom type ceExtEntDoorNotifEnable based on TruthValue"""
    defaultValue = 2


_CeExtEntDoorNotifEnable_Type.__name__ = "TruthValue"
_CeExtEntDoorNotifEnable_Object = MibScalar
ceExtEntDoorNotifEnable = _CeExtEntDoorNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 5, 1),
    _CeExtEntDoorNotifEnable_Type()
)
ceExtEntDoorNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceExtEntDoorNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntDoorNotifEnable.setDescription("This object controls the generation of ceExtEntDoorCloseNotif and ceExtEntDoorOpenNotif notifications as follows: 'true(1)' - the generation of ceExtEntDoorCloseNotif and ceExtEntDoorOpenNotif notifications are enabled. 'false(2)' - the generation of ceExtEntDoorCloseNotif and ceExtEntDoorOpenNotif notifications are disabled.")


class _CeExtEntBreakOutPortNotifEnable_Type(TruthValue):
    """Custom type ceExtEntBreakOutPortNotifEnable based on TruthValue"""
    defaultValue = 2


_CeExtEntBreakOutPortNotifEnable_Type.__name__ = "TruthValue"
_CeExtEntBreakOutPortNotifEnable_Object = MibScalar
ceExtEntBreakOutPortNotifEnable = _CeExtEntBreakOutPortNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 5, 2),
    _CeExtEntBreakOutPortNotifEnable_Type()
)
ceExtEntBreakOutPortNotifEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtEntBreakOutPortNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntBreakOutPortNotifEnable.setDescription("This object controls the generation of ceExtBreakOutPortInserted and ceExtBreakOutPortRemoved as follows: 'true(1)' - the generation of ceExtBreakOutPortInserted and ceExtBreakOutPortRemoved notifications is enabled. 'false(2)' - the generation of ceExtBreakOutPortInserted and ceExtBreakOutPortRemoved notifications is disabled.")


class _CeExtEntUsbModemNotifEnable_Type(TruthValue):
    """Custom type ceExtEntUsbModemNotifEnable based on TruthValue"""
    defaultValue = 2


_CeExtEntUsbModemNotifEnable_Type.__name__ = "TruthValue"
_CeExtEntUsbModemNotifEnable_Object = MibScalar
ceExtEntUsbModemNotifEnable = _CeExtEntUsbModemNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 5, 3),
    _CeExtEntUsbModemNotifEnable_Type()
)
ceExtEntUsbModemNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceExtEntUsbModemNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntUsbModemNotifEnable.setDescription("This object controls the generation of ceExtUSBModemPlugInNotif and ceExtUSBModemPlugOutNotif as follows: 'true(1)' - the generation of ceExtUSBModemPlugInNotif and ceExtUSBModemPlugOutNotif notifications is enabled. 'false(2)' - the generation of ceExtUSBModemPlugOutNotif and ceExtUSBModemPlugOutNotif notifications is disabled.")
_CeExtUSBModemTable_Object = MibTable
ceExtUSBModemTable = _CeExtUSBModemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6)
)
if mibBuilder.loadTexts:
    ceExtUSBModemTable.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemTable.setDescription("A table containing information of USB MODEMs on an entity.")
_CeExtUSBModemEntry_Object = MibTableRow
ceExtUSBModemEntry = _CeExtUSBModemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6, 1)
)
ceExtUSBModemEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceExtUSBModemEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemEntry.setDescription("An entry (conceptual row) in the ceExtUSBModemTable, containing information about an USB MODEM on an entity, identified by entPhysicalIndex.")


class _CeExtUSBModemIMEI_Type(SnmpAdminString):
    """Custom type ceExtUSBModemIMEI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CeExtUSBModemIMEI_Type.__name__ = "SnmpAdminString"
_CeExtUSBModemIMEI_Object = MibTableColumn
ceExtUSBModemIMEI = _CeExtUSBModemIMEI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6, 1, 1),
    _CeExtUSBModemIMEI_Type()
)
ceExtUSBModemIMEI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtUSBModemIMEI.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemIMEI.setReference("RFC 6155")
if mibBuilder.loadTexts:
    ceExtUSBModemIMEI.setDescription("The International Mobile Equipment Identifier (IMEI) of the USB-MODEM")


class _CeExtUSBModemIMSI_Type(SnmpAdminString):
    """Custom type ceExtUSBModemIMSI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CeExtUSBModemIMSI_Type.__name__ = "SnmpAdminString"
_CeExtUSBModemIMSI_Object = MibTableColumn
ceExtUSBModemIMSI = _CeExtUSBModemIMSI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6, 1, 2),
    _CeExtUSBModemIMSI_Type()
)
ceExtUSBModemIMSI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtUSBModemIMSI.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemIMSI.setReference("RFC 4186")
if mibBuilder.loadTexts:
    ceExtUSBModemIMSI.setDescription("The International Mobile Subscriber Identifier(IMSI) - for a GSM USB MODEM.")


class _CeExtUSBModemServiceProvider_Type(SnmpAdminString):
    """Custom type ceExtUSBModemServiceProvider based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CeExtUSBModemServiceProvider_Type.__name__ = "SnmpAdminString"
_CeExtUSBModemServiceProvider_Object = MibTableColumn
ceExtUSBModemServiceProvider = _CeExtUSBModemServiceProvider_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6, 1, 3),
    _CeExtUSBModemServiceProvider_Type()
)
ceExtUSBModemServiceProvider.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtUSBModemServiceProvider.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemServiceProvider.setDescription("The Service Provider name for a USB MODEM.")


class _CeExtUSBModemSignalStrength_Type(SnmpAdminString):
    """Custom type ceExtUSBModemSignalStrength based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CeExtUSBModemSignalStrength_Type.__name__ = "SnmpAdminString"
_CeExtUSBModemSignalStrength_Object = MibTableColumn
ceExtUSBModemSignalStrength = _CeExtUSBModemSignalStrength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 1, 6, 1, 4),
    _CeExtUSBModemSignalStrength_Type()
)
ceExtUSBModemSignalStrength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceExtUSBModemSignalStrength.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemSignalStrength.setDescription("The signal strength of the USB MODEM.")
_CeExtMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ceExtMIBNotificationPrefix = _CeExtMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2)
)
_CiscoEntityExtMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoEntityExtMIBNotifications = _CiscoEntityExtMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0)
)
_CiscoEntityExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoEntityExtMIBConformance = _CiscoEntityExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3)
)
_CiscoEntityExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntityExtMIBCompliances = _CiscoEntityExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1)
)
_CiscoEntityExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntityExtMIBGroups = _CiscoEntityExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2)
)
entPhysicalEntry.registerAugmentions(
    ("CISCO-ENTITY-EXT-MIB",
     "ceExtEntPhysicalEntry")
)
ceExtEntPhysicalEntry.setIndexNames(*entPhysicalEntry.getIndexNames())

# Managed Objects groups

ceExtPhysicalProcessorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 1)
)
ceExtPhysicalProcessorGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtProcessorRam"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtNVRAMSize"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtNVRAMUsed"))
)
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtPhysicalProcessorGroup.setDescription("The collection of objects which give information about the Processor RAM and NVRAM.")

ciscoEntityExtConfigRegGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 2)
)
ciscoEntityExtConfigRegGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtConfigRegister"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtConfigRegNext"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtConfigRegGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityExtConfigRegGroup.setDescription("The collection of objects which give information about configuration register. Implementation of this group is optional.")

ceExtSysBootImageListGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 3)
)
ceExtSysBootImageListGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageList")
)
if mibBuilder.loadTexts:
    ceExtSysBootImageListGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtSysBootImageListGroup.setDescription("A group containing an object providing information about the system boot images. Implementation of this group is optional.")

ciscoEntityExtLEDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 4)
)
ciscoEntityExtLEDGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtEntityLEDColor")
)
if mibBuilder.loadTexts:
    ciscoEntityExtLEDGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoEntityExtLEDGroup.setDescription("A collection of objects for giving led information.")

ceExtSysBootImageListGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 5)
)
ceExtSysBootImageListGroupRev1.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtKickstartImageList")
)
if mibBuilder.loadTexts:
    ceExtSysBootImageListGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ceExtSysBootImageListGroupRev1.setDescription("A group containing an object providing information about the system boot images. Implementation of this group is optional.")

ciscoExtEntityPhysicalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 6)
)
ciscoExtEntityPhysicalGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceEntPhysicalSecondSerialNum")
)
if mibBuilder.loadTexts:
    ciscoExtEntityPhysicalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoExtEntityPhysicalGroup.setDescription("The collection of objects for providing additional information about the physical entity. Implementation of this group is optional.")

ceExtPhyProcessorOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 7)
)
ceExtPhyProcessorOverflowGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtProcessorRamOverflow")
)
if mibBuilder.loadTexts:
    ceExtPhyProcessorOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtPhyProcessorOverflowGroup.setDescription("The collection of Overflow (upper 32-bit) objects which provides information about physical processor, when the entity runs on 64-bit Operating System (OS). This group is optional for the entities which run on 32-bit OS.")

ceExtPhyProcessorHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 8)
)
ceExtPhyProcessorHCGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtHCProcessorRam")
)
if mibBuilder.loadTexts:
    ceExtPhyProcessorHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtPhyProcessorHCGroup.setDescription("The collection of High Capacity (HC) objects which provides information about physical processor, when the entity runs on 64-bit Operating System (OS). This group is optional for the entities which run on 32-bit OS.")

ceExtEntDoorNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 10)
)
ceExtEntDoorNotifControlGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifEnable")
)
if mibBuilder.loadTexts:
    ceExtEntDoorNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtEntDoorNotifControlGroup.setDescription("A collection of objects providing control for entity door notifications.")

ceExtBreakOutPortNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 12)
)
ceExtBreakOutPortNotifControlGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtEntBreakOutPortNotifEnable")
)
if mibBuilder.loadTexts:
    ceExtBreakOutPortNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtBreakOutPortNotifControlGroup.setDescription("A collection of objects providing control for Breakout Port notifications.")

ceExtUSBModemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 13)
)
ceExtUSBModemGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemIMEI"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemIMSI"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemServiceProvider"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemSignalStrength"))
)
if mibBuilder.loadTexts:
    ceExtUSBModemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUSBModemGroup.setDescription("A collection of objects for giving USB MODEM config information.")

ceExtUsbModemNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 15)
)
ceExtUsbModemNotifControlGroup.setObjects(
    ("CISCO-ENTITY-EXT-MIB", "ceExtEntUsbModemNotifEnable")
)
if mibBuilder.loadTexts:
    ceExtUsbModemNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtUsbModemNotifControlGroup.setDescription("A collection of objects providing control for USB MODEM notifications.")

ceExtNVRAMOverflowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 16)
)
ceExtNVRAMOverflowGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtNVRAMSizeOverflow"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtNVRAMUsedOverflow"))
)
if mibBuilder.loadTexts:
    ceExtNVRAMOverflowGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtNVRAMOverflowGroup.setDescription("The collection of objects providing Overflow (upper 32-bit) objects for processor NVRAM information.")

ceExtHCNVRAMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 17)
)
ceExtHCNVRAMGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtHCNVRAMSize"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtHCNVRAMUsed"))
)
if mibBuilder.loadTexts:
    ceExtHCNVRAMGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceExtHCNVRAMGroup.setDescription("The collection of objects providing High Capacity (HC) objects for processor NVRAM information.")


# Notification objects

ceExtEntDoorCloseNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 1)
)
ceExtEntDoorCloseNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalDescr"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    ceExtEntDoorCloseNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtEntDoorCloseNotif.setDescription("A ceExtEntDoorCloseNotif is generated if the door of an entity has been closed.")

ceExtEntDoorOpenNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 2)
)
ceExtEntDoorOpenNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalDescr"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    ceExtEntDoorOpenNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtEntDoorOpenNotif.setDescription("A ceExtEntDoorOpenNotif is generated if the door of an entity has been opened.")

ceExtBreakOutPortInserted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 3)
)
ceExtBreakOutPortInserted.setObjects(
      *(("ENTITY-MIB", "entPhysicalContainedIn"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    ceExtBreakOutPortInserted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtBreakOutPortInserted.setDescription("The ceExtBreakOutPortInserted notification indicates that a Breakout port was inserted. The varbind for this notification indicates the entPhysicalIndex of the inserted Breakout port, and the entPhysicalIndex of the BreakOut Port module that contains this port.")

ceExtBreakOutPortRemoved = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 4)
)
ceExtBreakOutPortRemoved.setObjects(
      *(("ENTITY-MIB", "entPhysicalContainedIn"),
        ("ENTITY-MIB", "entPhysicalName"))
)
if mibBuilder.loadTexts:
    ceExtBreakOutPortRemoved.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtBreakOutPortRemoved.setDescription("The ceExtBreakOutPortRemoved notification indicates that a Breakout Port was removed. The varbind for this notification indicates the entPhysicalIndex of the removed Breakout port, and the entPhysicalIndex of the BreakOut Port module that contains this port.")

ceExtUSBModemPlugInNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 5)
)
ceExtUSBModemPlugInNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalContainedIn"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    ceExtUSBModemPlugInNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtUSBModemPlugInNotif.setDescription("The ceExtUSBModemPlugInNotif notification indicates that a USB MODEM was inserted. The varbind for this notification indicates the entPhysicalDescr of the inserted USB MODEM, and the entPhysicalIndex of the USB MODEM's container.")

ceExtUSBModemPlugOutNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 2, 0, 6)
)
ceExtUSBModemPlugOutNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalContainedIn"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    ceExtUSBModemPlugOutNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtUSBModemPlugOutNotif.setDescription("The ceExtUSBModemPlugOutNotif notification indicates that a USB MODEM was removed. The varbind for this notification indicates the entPhysicalDescr of the removed USB MODEM, and the entPhysicalIndex of the USB MODEM's container.")


# Notifications groups

ceExtEntDoorNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 9)
)
ceExtEntDoorNotifGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorCloseNotif"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorOpenNotif"))
)
if mibBuilder.loadTexts:
    ceExtEntDoorNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtEntDoorNotifGroup.setDescription("A collection of objects providing the notification information for door entitites.")

ceExtBreakOutPortNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 11)
)
ceExtBreakOutPortNotifGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortInserted"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortRemoved"))
)
if mibBuilder.loadTexts:
    ceExtBreakOutPortNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtBreakOutPortNotifGroup.setDescription("A collection of objects providing the notification information for supporting Breakout port feature.")

ceExtUsbModemNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 2, 14)
)
ceExtUsbModemNotificationsGroup.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemPlugInNotif"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemPlugOutNotif"))
)
if mibBuilder.loadTexts:
    ceExtUsbModemNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ceExtUsbModemNotificationsGroup.setDescription("A collection of notifications for USB MODEM removal and insertion.")


# Agent capabilities


# Module compliance

ciscoEntityExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 1)
)
ciscoEntityExtMIBCompliance.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBCompliance.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 2)
)
ciscoEntityExtMIBComplianceRev1.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev1.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 3)
)
ciscoEntityExtMIBComplianceRev2.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoExtEntityPhysicalGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev2.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 4)
)
ciscoEntityExtMIBComplianceRev3.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoExtEntityPhysicalGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorOverflowGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorHCGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev3.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 5)
)
ciscoEntityExtMIBComplianceRev4.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoExtEntityPhysicalGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorOverflowGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorHCGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev4.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 6)
)
ciscoEntityExtMIBComplianceRev5.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoExtEntityPhysicalGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorOverflowGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorHCGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifControlGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortNotifGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortNotifControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev5.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")

ciscoEntityExtMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 195, 3, 1, 7)
)
ciscoEntityExtMIBComplianceRev6.setObjects(
      *(("CISCO-ENTITY-EXT-MIB", "ceExtPhysicalProcessorGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtConfigRegGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoEntityExtLEDGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtSysBootImageListGroupRev1"),
        ("CISCO-ENTITY-EXT-MIB", "ciscoExtEntityPhysicalGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorOverflowGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtPhyProcessorHCGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtEntDoorNotifControlGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortNotifGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtBreakOutPortNotifControlGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUSBModemGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUsbModemNotificationsGroup"),
        ("CISCO-ENTITY-EXT-MIB", "ceExtUsbModemNotifControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityExtMIBComplianceRev6.setDescription("Compliance for SNMP Entities which support modules with CPU, NVRAM and configuration register.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-EXT-MIB",
    **{"ConfigRegisterValue": ConfigRegisterValue,
       "BootImageList": BootImageList,
       "ciscoEntityExtMIB": ciscoEntityExtMIB,
       "ciscoEntityExtMIBObjects": ciscoEntityExtMIBObjects,
       "ceExtPhysicalProcessorTable": ceExtPhysicalProcessorTable,
       "ceExtPhysicalProcessorEntry": ceExtPhysicalProcessorEntry,
       "ceExtProcessorRam": ceExtProcessorRam,
       "ceExtNVRAMSize": ceExtNVRAMSize,
       "ceExtNVRAMUsed": ceExtNVRAMUsed,
       "ceExtProcessorRamOverflow": ceExtProcessorRamOverflow,
       "ceExtHCProcessorRam": ceExtHCProcessorRam,
       "ceExtNVRAMSizeOverflow": ceExtNVRAMSizeOverflow,
       "ceExtHCNVRAMSize": ceExtHCNVRAMSize,
       "ceExtNVRAMUsedOverflow": ceExtNVRAMUsedOverflow,
       "ceExtHCNVRAMUsed": ceExtHCNVRAMUsed,
       "ceExtConfigRegTable": ceExtConfigRegTable,
       "ceExtConfigRegEntry": ceExtConfigRegEntry,
       "ceExtConfigRegister": ceExtConfigRegister,
       "ceExtConfigRegNext": ceExtConfigRegNext,
       "ceExtSysBootImageList": ceExtSysBootImageList,
       "ceExtKickstartImageList": ceExtKickstartImageList,
       "ceExtEntityLEDTable": ceExtEntityLEDTable,
       "ceExtEntityLEDEntry": ceExtEntityLEDEntry,
       "ceExtEntityLEDType": ceExtEntityLEDType,
       "ceExtEntityLEDColor": ceExtEntityLEDColor,
       "ceExtEntPhysicalTable": ceExtEntPhysicalTable,
       "ceExtEntPhysicalEntry": ceExtEntPhysicalEntry,
       "ceEntPhysicalSecondSerialNum": ceEntPhysicalSecondSerialNum,
       "ceExtNotificationControlObjects": ceExtNotificationControlObjects,
       "ceExtEntDoorNotifEnable": ceExtEntDoorNotifEnable,
       "ceExtEntBreakOutPortNotifEnable": ceExtEntBreakOutPortNotifEnable,
       "ceExtEntUsbModemNotifEnable": ceExtEntUsbModemNotifEnable,
       "ceExtUSBModemTable": ceExtUSBModemTable,
       "ceExtUSBModemEntry": ceExtUSBModemEntry,
       "ceExtUSBModemIMEI": ceExtUSBModemIMEI,
       "ceExtUSBModemIMSI": ceExtUSBModemIMSI,
       "ceExtUSBModemServiceProvider": ceExtUSBModemServiceProvider,
       "ceExtUSBModemSignalStrength": ceExtUSBModemSignalStrength,
       "ceExtMIBNotificationPrefix": ceExtMIBNotificationPrefix,
       "ciscoEntityExtMIBNotifications": ciscoEntityExtMIBNotifications,
       "ceExtEntDoorCloseNotif": ceExtEntDoorCloseNotif,
       "ceExtEntDoorOpenNotif": ceExtEntDoorOpenNotif,
       "ceExtBreakOutPortInserted": ceExtBreakOutPortInserted,
       "ceExtBreakOutPortRemoved": ceExtBreakOutPortRemoved,
       "ceExtUSBModemPlugInNotif": ceExtUSBModemPlugInNotif,
       "ceExtUSBModemPlugOutNotif": ceExtUSBModemPlugOutNotif,
       "ciscoEntityExtMIBConformance": ciscoEntityExtMIBConformance,
       "ciscoEntityExtMIBCompliances": ciscoEntityExtMIBCompliances,
       "ciscoEntityExtMIBCompliance": ciscoEntityExtMIBCompliance,
       "ciscoEntityExtMIBComplianceRev1": ciscoEntityExtMIBComplianceRev1,
       "ciscoEntityExtMIBComplianceRev2": ciscoEntityExtMIBComplianceRev2,
       "ciscoEntityExtMIBComplianceRev3": ciscoEntityExtMIBComplianceRev3,
       "ciscoEntityExtMIBComplianceRev4": ciscoEntityExtMIBComplianceRev4,
       "ciscoEntityExtMIBComplianceRev5": ciscoEntityExtMIBComplianceRev5,
       "ciscoEntityExtMIBComplianceRev6": ciscoEntityExtMIBComplianceRev6,
       "ciscoEntityExtMIBGroups": ciscoEntityExtMIBGroups,
       "ceExtPhysicalProcessorGroup": ceExtPhysicalProcessorGroup,
       "ciscoEntityExtConfigRegGroup": ciscoEntityExtConfigRegGroup,
       "ceExtSysBootImageListGroup": ceExtSysBootImageListGroup,
       "ciscoEntityExtLEDGroup": ciscoEntityExtLEDGroup,
       "ceExtSysBootImageListGroupRev1": ceExtSysBootImageListGroupRev1,
       "ciscoExtEntityPhysicalGroup": ciscoExtEntityPhysicalGroup,
       "ceExtPhyProcessorOverflowGroup": ceExtPhyProcessorOverflowGroup,
       "ceExtPhyProcessorHCGroup": ceExtPhyProcessorHCGroup,
       "ceExtEntDoorNotifGroup": ceExtEntDoorNotifGroup,
       "ceExtEntDoorNotifControlGroup": ceExtEntDoorNotifControlGroup,
       "ceExtBreakOutPortNotifGroup": ceExtBreakOutPortNotifGroup,
       "ceExtBreakOutPortNotifControlGroup": ceExtBreakOutPortNotifControlGroup,
       "ceExtUSBModemGroup": ceExtUSBModemGroup,
       "ceExtUsbModemNotificationsGroup": ceExtUsbModemNotificationsGroup,
       "ceExtUsbModemNotifControlGroup": ceExtUsbModemNotifControlGroup,
       "ceExtNVRAMOverflowGroup": ceExtNVRAMOverflowGroup,
       "ceExtHCNVRAMGroup": ceExtHCNVRAMGroup}
)
