# SNMP MIB module (CISCO-WAN-VISM-TONE-PLAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-VISM-TONE-PLAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:15 2026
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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

vismTonePlanGrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24)
)
if mibBuilder.loadTexts:
    vismTonePlanGrpMIB.setRevisions(
        ("2003-12-17 00:00",
         "2003-04-23 00:00",
         "2002-07-19 00:00",
         "2001-12-26 00:00",
         "2001-08-05 00:00",
         "2001-04-03 00:00")
    )
if mibBuilder.loadTexts:
    vismTonePlanGrpMIB.setLastUpdated("200312170000Z")
if mibBuilder.loadTexts:
    vismTonePlanGrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    vismTonePlanGrpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    vismTonePlanGrpMIB.setDescription("The MIB module is defined to configure the programmable Tone Plan feature on VISM. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismTonePlanGrpMIBObjects_ObjectIdentity = ObjectIdentity
vismTonePlanGrpMIBObjects = _VismTonePlanGrpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1)
)
_VismTonePlan_ObjectIdentity = ObjectIdentity
vismTonePlan = _VismTonePlan_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1)
)
_VismTonePlanControlGrp_ObjectIdentity = ObjectIdentity
vismTonePlanControlGrp = _VismTonePlanControlGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 1)
)
_TonePlanCurrentSize_Type = Integer32
_TonePlanCurrentSize_Object = MibScalar
tonePlanCurrentSize = _TonePlanCurrentSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 1, 1),
    _TonePlanCurrentSize_Type()
)
tonePlanCurrentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tonePlanCurrentSize.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanCurrentSize.setDescription("This object specifies the number of entries in vismTonePlanTable. ")
_VismTonePlanTableGrp_ObjectIdentity = ObjectIdentity
vismTonePlanTableGrp = _VismTonePlanTableGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2)
)
_VismTonePlanTable_Object = MibTable
vismTonePlanTable = _VismTonePlanTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    vismTonePlanTable.setStatus("current")
if mibBuilder.loadTexts:
    vismTonePlanTable.setDescription("This table contains configuration information about different Tone Plans. The first 32 entries of the table are 'provisionable' followed by an implementation specific number of 'builtIn' entries. ")
_VismTonePlanEntry_Object = MibTableRow
vismTonePlanEntry = _VismTonePlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1)
)
vismTonePlanEntry.setIndexNames(
    (0, "CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanIndex"),
)
if mibBuilder.loadTexts:
    vismTonePlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismTonePlanEntry.setDescription("An entry in the vismTonePlanTable. Each entry consists of configuration information for a specific Tone Plan. The vismTonePlanTable is of fixed size with a predefined number of entries, where each entry contains usable information or not depending upon the value of the tonePlanEntryStatus MIB object. The configuration is retained after VISM card reboots. tonePlanRegionName, tonePlanVersionNumber, and tonePlanFileName can be modified only if the tonePlanProvisionFlag is 'provisionable' and tonePlanEntryStatus is 'configured' when loading a new tone plan (see MIB object tonePlanEntryStatus below). After the new tone plan is loaded, these three MIB objects may not be modified. To change these objects, the entry in this table must be deleted, and all objects re-added with new corrected values. The rest of the entries of this table, (the 'builtIn' ones) cannot be modified after the table is build at reload time. ")


class _TonePlanIndex_Type(Integer32):
    """Custom type tonePlanIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_TonePlanIndex_Type.__name__ = "Integer32"
_TonePlanIndex_Object = MibTableColumn
tonePlanIndex = _TonePlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 1),
    _TonePlanIndex_Type()
)
tonePlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tonePlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanIndex.setDescription(" Serves as index to this table. However, the maximum entry allowed is specify in tonePlanCurrentSize. ")


class _TonePlanEntryStatus_Type(Integer32):
    """Custom type tonePlanEntryStatus based on Integer32"""
    defaultValue = 1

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
        *(("unused", 1),
          ("configured", 2),
          ("reloading", 3),
          ("lostFile", 4))
    )


_TonePlanEntryStatus_Type.__name__ = "Integer32"
_TonePlanEntryStatus_Object = MibTableColumn
tonePlanEntryStatus = _TonePlanEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 2),
    _TonePlanEntryStatus_Type()
)
tonePlanEntryStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tonePlanEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanEntryStatus.setDescription(" This attribute specifies the status of this entry as to whether this entry (row) contains usable Tone Plan configuration information (object is set to 'configured'), or if it is empty (object is set to 'unused'), or if is temporarily (object is set to 'reloading') or permanently (object is set to 'lostFile') unusable. This tone plan information for this row can be used by a DS-1 line only if this object has a value of 'configured (2)'. To add a configured entry in the vismTonePlanTable table, there must be an existing empty row with its entry status set to 'unused(1)'. Then before this empty row in the vismTonePlanTable table can be changed to 'configured', it must, in one single operation, be given all the usable values necessary to be stored in the tonePlanRegionName, tonePlanVersionNumber and tonePlanFileName MIB objects for this row. In addition, those values for the tonePlanRegionName and tonePlanVersionNumber MIB objects pair must be unique with respect to every other row of the vismTonePlanTable. Then, as this existing empty row is set with all three valid entries for the tonePlanRegionName, tonePlanVersionNumber, and tonePlanFileName MIB objects, the Entry Status MIB object for this row will be finally, internally, set to 'configured(2)'. This final 'configured' status is the direct result of correctly setting these three MIB objects with valid data. In no case will an external manager be able to directly set this MIB object to 'configured(2)' by a SNMP set command, for such a single stand alone command will be rejected. Once a table entry is set to 'configured(2)' with valid tonePlanRegionName, tonePlanVersionNumber, and tonePlanFileName MIB objects for this row, then these MIB objects may not be modified by any subsequent SNMP set command. In the case where a row needs to have these objects changed, this entry must be cleared from the table (paragraph below) and a new entry added by the add process above. Once an entry exists in the vismTonePlanTable table it may be cleared and set to unused by setting this MIB object to 'unused(1)'. But before the entry status of any entry in this table can be set to 'unused(1)', there is a check to make sure there is no vismDsx1TonePlanRegion MIB object and vismDsx1TonePlanVersion MIB object pair in the dsx1VismCnfGrpTable MIB table that may point to or refer to this table entry (row) with its unique tonePlanRegionName and tonePlanVersionNumber. Once the entry status of an entry in this table is set to 'unused(1)', all the other MIB objects for this table row are set to defaults or to NULL. Once an entry is 'configured', if a subsequent card reset occurs the VISM card will attempt to restore all of the configuration information by doing the normal download of the latest MIB database, set all 'configured (2)' MIB objects to 'reloading (3)', and then do an automatic background process to retrieve all of the tone plan files from the server since they were not downloaded by the PXM. If this retrieval of the tone plan files succeeds then this MIB object will be set back to 'configured (2)'. If this file retrieval does not succeed, then this MIB object will be set to 'lostFile (4)'. In no way will an external manager be able to directly set this MIB object to 'reloading (3)' or 'lostFile (4)' by a SNMP set command. ")


class _TonePlanProvisionFlag_Type(Integer32):
    """Custom type tonePlanProvisionFlag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("builtIn", 1),
          ("provisionable", 2))
    )


_TonePlanProvisionFlag_Type.__name__ = "Integer32"
_TonePlanProvisionFlag_Object = MibTableColumn
tonePlanProvisionFlag = _TonePlanProvisionFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 3),
    _TonePlanProvisionFlag_Type()
)
tonePlanProvisionFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tonePlanProvisionFlag.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanProvisionFlag.setDescription(" This attribute specifies whether this entry contains predefined Tone Plan configuration information from internal firmware code (object is set to 'builtIn') or if it has been configured with tone plan configuration information that has been downloaded from the PXM (object is set to unused). Only entries that are provisionable may have their tonePlanEntryStatus MIB object marked as unused in this table. BuiltIn entries may not be marked as unused. ")


class _TonePlanRegionName_Type(DisplayString):
    """Custom type tonePlanRegionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_TonePlanRegionName_Type.__name__ = "DisplayString"
_TonePlanRegionName_Object = MibTableColumn
tonePlanRegionName = _TonePlanRegionName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 4),
    _TonePlanRegionName_Type()
)
tonePlanRegionName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tonePlanRegionName.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanRegionName.setDescription(" The region (or country) for which this tone plan is defined. Any other entry in this table may have an identical name, but the combination of tonePlanRegionName and tonePlanVersionNumber must be unique. This field may be from 1 to 64 alphabetic, numeric, or underscore characters long, with no embedded spaces. A NULL entry will consist of a single space character of length one. ")


class _TonePlanVersionNumber_Type(Integer32):
    """Custom type tonePlanVersionNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_TonePlanVersionNumber_Type.__name__ = "Integer32"
_TonePlanVersionNumber_Object = MibTableColumn
tonePlanVersionNumber = _TonePlanVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 5),
    _TonePlanVersionNumber_Type()
)
tonePlanVersionNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tonePlanVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanVersionNumber.setDescription(" This attribute specifies this entry's version number for a tone plan for a region. Multiple tone plans may be defined for each region, but each of these tone plans must have a unique tonePlanRegionName and tonePlanVersionNumber. When a new tone plan is added for a region, it should be added with a newer(larger) version number. Allowed values are in range (1..65535) but a value of zero being set in this object means that this object is a NULL entry. ")


class _TonePlanFileName_Type(DisplayString):
    """Custom type tonePlanFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_TonePlanFileName_Type.__name__ = "DisplayString"
_TonePlanFileName_Object = MibTableColumn
tonePlanFileName = _TonePlanFileName_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 2, 1, 1, 6),
    _TonePlanFileName_Type()
)
tonePlanFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    tonePlanFileName.setStatus("current")
if mibBuilder.loadTexts:
    tonePlanFileName.setDescription(" This is the name of a valid file stored on the TFTP server which contains the tone definitions. A missing or invalid file name will cause a failure in the configuration of this entry. If this entry points to a build-in tone plan predefined in firmware, then this name will be: 'BUILTIN'. Provisionable file names are not allowed to have the string 'BUILTIN' as their names. This field may be from 1 to 32 alphabetic, numeric, or underscore characters (no embedded spaces) long for a valid entry. A NULL entry will consist of a single space character of length one. ")
_VismConfigToneDetectGrp_ObjectIdentity = ObjectIdentity
vismConfigToneDetectGrp = _VismConfigToneDetectGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3)
)
_VismConfigToneDetectTable_Object = MibTable
vismConfigToneDetectTable = _VismConfigToneDetectTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    vismConfigToneDetectTable.setStatus("current")
if mibBuilder.loadTexts:
    vismConfigToneDetectTable.setDescription("This table contains the list of user configurable dual frequency tones that can be detected on VISM. The call agent can request the VISM to detect any of the tones defined in this table. Entries to this table can only be added or deleted, not modified. Individual parameters within a row cannot be changed without deleting and re-adding the entry. ")
_VismConfigToneDetectEntry_Object = MibTableRow
vismConfigToneDetectEntry = _VismConfigToneDetectEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1)
)
vismConfigToneDetectEntry.setIndexNames(
    (0, "CISCO-WAN-VISM-TONE-PLAN-MIB", "vismConfigToneDetectNum"),
)
if mibBuilder.loadTexts:
    vismConfigToneDetectEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismConfigToneDetectEntry.setDescription("This is the primary entry in the vismConfigToneDetectTable. Each entry references a User configurable dual frequency tones that can be detected on VISM. ")


class _VismConfigToneDetectNum_Type(Integer32):
    """Custom type vismConfigToneDetectNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_VismConfigToneDetectNum_Type.__name__ = "Integer32"
_VismConfigToneDetectNum_Object = MibTableColumn
vismConfigToneDetectNum = _VismConfigToneDetectNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 1),
    _VismConfigToneDetectNum_Type()
)
vismConfigToneDetectNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismConfigToneDetectNum.setStatus("current")
if mibBuilder.loadTexts:
    vismConfigToneDetectNum.setDescription("This is the index of this table. Currently only tones 1 to 10 are used and call agent can request up to ten tones to be detected on different endpoints at any point in time. ")


class _VismEventCode_Type(Integer32):
    """Custom type vismEventCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismEventCode_Type.__name__ = "Integer32"
_VismEventCode_Object = MibTableColumn
vismEventCode = _VismEventCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 2),
    _VismEventCode_Type()
)
vismEventCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismEventCode.setStatus("current")
if mibBuilder.loadTexts:
    vismEventCode.setDescription("This is the secondary index of this table. Call agent can request supervision tone detection indexed by this field. The values of event code are mapped from the subscriber line event codes defined in RFC2833. Currently VISM supports detection of only a handful of supervision tones like Ringing, Busy, Dial-Tone and SIT tones. ")
_VismConfigToneDetectRowStatus_Type = RowStatus
_VismConfigToneDetectRowStatus_Object = MibTableColumn
vismConfigToneDetectRowStatus = _VismConfigToneDetectRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 3),
    _VismConfigToneDetectRowStatus_Type()
)
vismConfigToneDetectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismConfigToneDetectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismConfigToneDetectRowStatus.setDescription("Controls the creation and deletion of a Config Tone. An entry may be created using the 'createAndGo' option. When the row is successfully created, the vismConfigToneDetectRowStatus would be set to 'active' by the agent. An entry may be deleted by setting the vismConfigToneDetectRowStatus to 'destroy'. ")


class _VismFreqMaxDeviation_Type(Integer32):
    """Custom type vismFreqMaxDeviation based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 125),
    )


_VismFreqMaxDeviation_Type.__name__ = "Integer32"
_VismFreqMaxDeviation_Object = MibTableColumn
vismFreqMaxDeviation = _VismFreqMaxDeviation_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 4),
    _VismFreqMaxDeviation_Type()
)
vismFreqMaxDeviation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqMaxDeviation.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqMaxDeviation.setUnits("Hz")
if mibBuilder.loadTexts:
    vismFreqMaxDeviation.setDescription("Specifies the maximum frequency deviation to be used by VISM when detecting a specific dual frequency tone. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismFreqMaxPower_Type(Integer32):
    """Custom type vismFreqMaxPower based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_VismFreqMaxPower_Type.__name__ = "Integer32"
_VismFreqMaxPower_Object = MibTableColumn
vismFreqMaxPower = _VismFreqMaxPower_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 5),
    _VismFreqMaxPower_Type()
)
vismFreqMaxPower.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqMaxPower.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqMaxPower.setUnits("dB")
if mibBuilder.loadTexts:
    vismFreqMaxPower.setDescription("Specifies the maximum frequency power to be used by VISM when detecting a specific dual frequency tone. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismFreqMinPower_Type(Integer32):
    """Custom type vismFreqMinPower based on Integer32"""
    defaultValue = 35

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 35),
    )


_VismFreqMinPower_Type.__name__ = "Integer32"
_VismFreqMinPower_Object = MibTableColumn
vismFreqMinPower = _VismFreqMinPower_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 6),
    _VismFreqMinPower_Type()
)
vismFreqMinPower.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqMinPower.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqMinPower.setUnits("dB")
if mibBuilder.loadTexts:
    vismFreqMinPower.setDescription("Specifies the minimum frequency power to be used by VISM when detecting a specific dual frequency tone. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismFreqPowerTwist_Type(Integer32):
    """Custom type vismFreqPowerTwist based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_VismFreqPowerTwist_Type.__name__ = "Integer32"
_VismFreqPowerTwist_Object = MibTableColumn
vismFreqPowerTwist = _VismFreqPowerTwist_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 7),
    _VismFreqPowerTwist_Type()
)
vismFreqPowerTwist.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqPowerTwist.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqPowerTwist.setUnits("dB")
if mibBuilder.loadTexts:
    vismFreqPowerTwist.setDescription("Specifies the maximum frequency power twist permitted between the two frequencies used by VISM when detecting a dual frequency tone. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismFreqMaxDelay_Type(Integer32):
    """Custom type vismFreqMaxDelay based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismFreqMaxDelay_Type.__name__ = "Integer32"
_VismFreqMaxDelay_Object = MibTableColumn
vismFreqMaxDelay = _VismFreqMaxDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 8),
    _VismFreqMaxDelay_Type()
)
vismFreqMaxDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqMaxDelay.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqMaxDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismFreqMaxDelay.setDescription("Specifies the maximum frequency delay to be used by VISM when detecting a dual frequency tone. Please refer the VISM configuration guide for standard values to be used for this field. It is measured in units of 10ms. ")


class _VismMinOnCadence_Type(Integer32):
    """Custom type vismMinOnCadence based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 100),
    )


_VismMinOnCadence_Type.__name__ = "Integer32"
_VismMinOnCadence_Object = MibTableColumn
vismMinOnCadence = _VismMinOnCadence_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 9),
    _VismMinOnCadence_Type()
)
vismMinOnCadence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismMinOnCadence.setStatus("current")
if mibBuilder.loadTexts:
    vismMinOnCadence.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismMinOnCadence.setDescription("Specifies the minimum tone cycle ON time that is necessary for the VISM to detect the dual frequency tone. The vismMinOnCadence has to be less than vismFreqOnCadence value. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismMaxOffCadence_Type(Integer32):
    """Custom type vismMaxOffCadence based on Integer32"""
    defaultValue = 450

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 5000),
    )


_VismMaxOffCadence_Type.__name__ = "Integer32"
_VismMaxOffCadence_Object = MibTableColumn
vismMaxOffCadence = _VismMaxOffCadence_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 10),
    _VismMaxOffCadence_Type()
)
vismMaxOffCadence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismMaxOffCadence.setStatus("current")
if mibBuilder.loadTexts:
    vismMaxOffCadence.setDescription("Specifies the maximum tone cycle OFF time that is necessary for the VISM to detect the dual frequency tone. The vismMaxOffCadence should be greater than vismFreqOffCadence value. Please refer the VISM configuration guide for standard values to be used for this field. ")


class _VismFreqNumOfCadenceMatch_Type(Integer32):
    """Custom type vismFreqNumOfCadenceMatch based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 6),
    )


_VismFreqNumOfCadenceMatch_Type.__name__ = "Integer32"
_VismFreqNumOfCadenceMatch_Object = MibTableColumn
vismFreqNumOfCadenceMatch = _VismFreqNumOfCadenceMatch_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 11),
    _VismFreqNumOfCadenceMatch_Type()
)
vismFreqNumOfCadenceMatch.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqNumOfCadenceMatch.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqNumOfCadenceMatch.setDescription("Specifies the number of pairs of the dual frequency that needs to be detected. Currently ten pairs of frequency can be detected by the DSP. ")


class _VismFrequency1_Type(Integer32):
    """Custom type vismFrequency1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_VismFrequency1_Type.__name__ = "Integer32"
_VismFrequency1_Object = MibTableColumn
vismFrequency1 = _VismFrequency1_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 12),
    _VismFrequency1_Type()
)
vismFrequency1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFrequency1.setStatus("current")
if mibBuilder.loadTexts:
    vismFrequency1.setUnits("Hz")
if mibBuilder.loadTexts:
    vismFrequency1.setDescription("Specifies the 1st frequency component of the dual frequency to be detected by the VISM. ")


class _VismFrequency2_Type(Integer32):
    """Custom type vismFrequency2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3800),
    )


_VismFrequency2_Type.__name__ = "Integer32"
_VismFrequency2_Object = MibTableColumn
vismFrequency2 = _VismFrequency2_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 13),
    _VismFrequency2_Type()
)
vismFrequency2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFrequency2.setStatus("current")
if mibBuilder.loadTexts:
    vismFrequency2.setUnits("Hz")
if mibBuilder.loadTexts:
    vismFrequency2.setDescription("Specifies the 2nd frequency component of the dual frequency to be detected by the DSP. A value of 0 means this is a single frequency. The range of 1 to 279 is not a valid range in the DSP. ")


class _VismFreqOnCadence_Type(Integer32):
    """Custom type vismFreqOnCadence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 5000),
    )


_VismFreqOnCadence_Type.__name__ = "Integer32"
_VismFreqOnCadence_Object = MibTableColumn
vismFreqOnCadence = _VismFreqOnCadence_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 14),
    _VismFreqOnCadence_Type()
)
vismFreqOnCadence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqOnCadence.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqOnCadence.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismFreqOnCadence.setDescription("The On time in each cycle of the dual frequency to be detected by the DSP. The vismFreqOnCadence has to be less than vismMinOnCadence value. It is measured in units of 10ms. ")


class _VismFreqOffCadence_Type(Integer32):
    """Custom type vismFreqOffCadence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 5000),
    )


_VismFreqOffCadence_Type.__name__ = "Integer32"
_VismFreqOffCadence_Object = MibTableColumn
vismFreqOffCadence = _VismFreqOffCadence_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 3, 1, 1, 15),
    _VismFreqOffCadence_Type()
)
vismFreqOffCadence.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vismFreqOffCadence.setStatus("current")
if mibBuilder.loadTexts:
    vismFreqOffCadence.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismFreqOffCadence.setDescription("The Off time in each cycle of the dual frequency to be detected by the DSP. The vismFreqOffCadence should be lesser than the vismMaxOffCadence value. It is measured in units of 10ms. ")
_VismSequentialToneDetectGrp_ObjectIdentity = ObjectIdentity
vismSequentialToneDetectGrp = _VismSequentialToneDetectGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4)
)


class _SeqToneNumOfFrequencies_Type(Integer32):
    """Custom type seqToneNumOfFrequencies based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_SeqToneNumOfFrequencies_Type.__name__ = "Integer32"
_SeqToneNumOfFrequencies_Object = MibScalar
seqToneNumOfFrequencies = _SeqToneNumOfFrequencies_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 1),
    _SeqToneNumOfFrequencies_Type()
)
seqToneNumOfFrequencies.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneNumOfFrequencies.setStatus("current")
if mibBuilder.loadTexts:
    seqToneNumOfFrequencies.setDescription(" The number of single frequencies which have to be detected by the sequential tone detector command on VISM. The frequencies should specified below (seqToneFrequency1 to seqToneFrequency10). This number should correspond to the non-zero frequency values seqToneFrequency1 to seqToneFrequency10. ")


class _SeqToneEventID_Type(Integer32):
    """Custom type seqToneEventID based on Integer32"""
    defaultValue = 74

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_SeqToneEventID_Type.__name__ = "Integer32"
_SeqToneEventID_Object = MibScalar
seqToneEventID = _SeqToneEventID_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 2),
    _SeqToneEventID_Type()
)
seqToneEventID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneEventID.setStatus("current")
if mibBuilder.loadTexts:
    seqToneEventID.setDescription(" The eventID corresponding to the sequential frequency. Currently only supports Event 74 (SIT tone) ")


class _SeqToneDurationOfEachTone_Type(Integer32):
    """Custom type seqToneDurationOfEachTone based on Integer32"""
    defaultValue = 33

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_SeqToneDurationOfEachTone_Type.__name__ = "Integer32"
_SeqToneDurationOfEachTone_Object = MibScalar
seqToneDurationOfEachTone = _SeqToneDurationOfEachTone_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 3),
    _SeqToneDurationOfEachTone_Type()
)
seqToneDurationOfEachTone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneDurationOfEachTone.setStatus("current")
if mibBuilder.loadTexts:
    seqToneDurationOfEachTone.setDescription(" Nominal tone duration of each single tone in counts of 10ms used with sequential tone detector on VISM DSP. ")


class _SeqToneGapBetweenEachTone_Type(Integer32):
    """Custom type seqToneGapBetweenEachTone based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_SeqToneGapBetweenEachTone_Type.__name__ = "Integer32"
_SeqToneGapBetweenEachTone_Object = MibScalar
seqToneGapBetweenEachTone = _SeqToneGapBetweenEachTone_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 4),
    _SeqToneGapBetweenEachTone_Type()
)
seqToneGapBetweenEachTone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneGapBetweenEachTone.setStatus("current")
if mibBuilder.loadTexts:
    seqToneGapBetweenEachTone.setDescription(" Nominal silence gap duration between each tone in 10ms used with sequential tone detector on VISM DSP. ")


class _SeqToneDurationDeviation_Type(Integer32):
    """Custom type seqToneDurationDeviation based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_SeqToneDurationDeviation_Type.__name__ = "Integer32"
_SeqToneDurationDeviation_Object = MibScalar
seqToneDurationDeviation = _SeqToneDurationDeviation_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 5),
    _SeqToneDurationDeviation_Type()
)
seqToneDurationDeviation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneDurationDeviation.setStatus("current")
if mibBuilder.loadTexts:
    seqToneDurationDeviation.setDescription(" Tone duration deviation allowed in 10ms used with sequential tone detector on VISM DSP. ")


class _SeqToneMaximumGapDuration_Type(Integer32):
    """Custom type seqToneMaximumGapDuration based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_SeqToneMaximumGapDuration_Type.__name__ = "Integer32"
_SeqToneMaximumGapDuration_Object = MibScalar
seqToneMaximumGapDuration = _SeqToneMaximumGapDuration_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 6),
    _SeqToneMaximumGapDuration_Type()
)
seqToneMaximumGapDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneMaximumGapDuration.setStatus("current")
if mibBuilder.loadTexts:
    seqToneMaximumGapDuration.setDescription(" Maximum tone duration allowed in 10ms used with sequential tone detector on VISM DSP. ")


class _SeqToneGapDurationDeviation_Type(Integer32):
    """Custom type seqToneGapDurationDeviation based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_SeqToneGapDurationDeviation_Type.__name__ = "Integer32"
_SeqToneGapDurationDeviation_Object = MibScalar
seqToneGapDurationDeviation = _SeqToneGapDurationDeviation_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 7),
    _SeqToneGapDurationDeviation_Type()
)
seqToneGapDurationDeviation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneGapDurationDeviation.setStatus("current")
if mibBuilder.loadTexts:
    seqToneGapDurationDeviation.setDescription(" Tone duration deviation allowed in 10ms used with sequential tone detector on VISM DSP. ")


class _SeqToneFreqDeviation_Type(Integer32):
    """Custom type seqToneFreqDeviation based on Integer32"""
    defaultValue = 40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_SeqToneFreqDeviation_Type.__name__ = "Integer32"
_SeqToneFreqDeviation_Object = MibScalar
seqToneFreqDeviation = _SeqToneFreqDeviation_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 8),
    _SeqToneFreqDeviation_Type()
)
seqToneFreqDeviation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFreqDeviation.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFreqDeviation.setDescription(" Frequency deviation allowed (1 - 1000 Hz) used with sequential tone detector on VISM DSP. ")


class _SeqTonePowerLevelCeiling_Type(Integer32):
    """Custom type seqTonePowerLevelCeiling based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 40),
    )


_SeqTonePowerLevelCeiling_Type.__name__ = "Integer32"
_SeqTonePowerLevelCeiling_Object = MibScalar
seqTonePowerLevelCeiling = _SeqTonePowerLevelCeiling_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 9),
    _SeqTonePowerLevelCeiling_Type()
)
seqTonePowerLevelCeiling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqTonePowerLevelCeiling.setStatus("current")
if mibBuilder.loadTexts:
    seqTonePowerLevelCeiling.setDescription(" Maximum ceiling power level of the sequential frequency tone (absolute value in dBm) used with sequential tone detector on VISM DSP. Range from 0 to 40 (0 to -40dB) ")


class _SeqTonePowerLevelFloor_Type(Integer32):
    """Custom type seqTonePowerLevelFloor based on Integer32"""
    defaultValue = 40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 40),
    )


_SeqTonePowerLevelFloor_Type.__name__ = "Integer32"
_SeqTonePowerLevelFloor_Object = MibScalar
seqTonePowerLevelFloor = _SeqTonePowerLevelFloor_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 10),
    _SeqTonePowerLevelFloor_Type()
)
seqTonePowerLevelFloor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqTonePowerLevelFloor.setStatus("current")
if mibBuilder.loadTexts:
    seqTonePowerLevelFloor.setDescription(" Lowest (floor) power level of the sequential frequency tone (absolute value in dBm) used with sequential tone detector on VISM DSP. Range from 0 to 40 (0 to -40dB) ")


class _SeqToneFrequency1_Type(Integer32):
    """Custom type seqToneFrequency1 based on Integer32"""
    defaultValue = 950

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency1_Type.__name__ = "Integer32"
_SeqToneFrequency1_Object = MibScalar
seqToneFrequency1 = _SeqToneFrequency1_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 11),
    _SeqToneFrequency1_Type()
)
seqToneFrequency1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency1.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency1.setDescription(" 1st frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency2_Type(Integer32):
    """Custom type seqToneFrequency2 based on Integer32"""
    defaultValue = 1400

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency2_Type.__name__ = "Integer32"
_SeqToneFrequency2_Object = MibScalar
seqToneFrequency2 = _SeqToneFrequency2_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 12),
    _SeqToneFrequency2_Type()
)
seqToneFrequency2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency2.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency2.setDescription(" 2nd frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency3_Type(Integer32):
    """Custom type seqToneFrequency3 based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency3_Type.__name__ = "Integer32"
_SeqToneFrequency3_Object = MibScalar
seqToneFrequency3 = _SeqToneFrequency3_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 13),
    _SeqToneFrequency3_Type()
)
seqToneFrequency3.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency3.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency3.setDescription(" 3rd frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency4_Type(Integer32):
    """Custom type seqToneFrequency4 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency4_Type.__name__ = "Integer32"
_SeqToneFrequency4_Object = MibScalar
seqToneFrequency4 = _SeqToneFrequency4_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 14),
    _SeqToneFrequency4_Type()
)
seqToneFrequency4.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency4.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency4.setDescription(" 4th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency5_Type(Integer32):
    """Custom type seqToneFrequency5 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency5_Type.__name__ = "Integer32"
_SeqToneFrequency5_Object = MibScalar
seqToneFrequency5 = _SeqToneFrequency5_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 15),
    _SeqToneFrequency5_Type()
)
seqToneFrequency5.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency5.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency5.setDescription(" 5th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency6_Type(Integer32):
    """Custom type seqToneFrequency6 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency6_Type.__name__ = "Integer32"
_SeqToneFrequency6_Object = MibScalar
seqToneFrequency6 = _SeqToneFrequency6_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 16),
    _SeqToneFrequency6_Type()
)
seqToneFrequency6.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency6.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency6.setDescription(" 6th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency7_Type(Integer32):
    """Custom type seqToneFrequency7 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency7_Type.__name__ = "Integer32"
_SeqToneFrequency7_Object = MibScalar
seqToneFrequency7 = _SeqToneFrequency7_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 17),
    _SeqToneFrequency7_Type()
)
seqToneFrequency7.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency7.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency7.setDescription(" 7th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency8_Type(Integer32):
    """Custom type seqToneFrequency8 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency8_Type.__name__ = "Integer32"
_SeqToneFrequency8_Object = MibScalar
seqToneFrequency8 = _SeqToneFrequency8_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 18),
    _SeqToneFrequency8_Type()
)
seqToneFrequency8.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency8.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency8.setDescription(" 8th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency9_Type(Integer32):
    """Custom type seqToneFrequency9 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency9_Type.__name__ = "Integer32"
_SeqToneFrequency9_Object = MibScalar
seqToneFrequency9 = _SeqToneFrequency9_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 19),
    _SeqToneFrequency9_Type()
)
seqToneFrequency9.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency9.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency9.setDescription(" 9th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")


class _SeqToneFrequency10_Type(Integer32):
    """Custom type seqToneFrequency10 based on Integer32"""
    defaultValue = 280

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_SeqToneFrequency10_Type.__name__ = "Integer32"
_SeqToneFrequency10_Object = MibScalar
seqToneFrequency10 = _SeqToneFrequency10_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 1, 1, 4, 20),
    _SeqToneFrequency10_Type()
)
seqToneFrequency10.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    seqToneFrequency10.setStatus("current")
if mibBuilder.loadTexts:
    seqToneFrequency10.setDescription(" 10th frequency in the SequentialTone to detect (280 - 3800), used with sequential tone detector on VISM DSP. ")
_VismToneNotificationPrefix_ObjectIdentity = ObjectIdentity
vismToneNotificationPrefix = _VismToneNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 2)
)
_VismToneNotifications_ObjectIdentity = ObjectIdentity
vismToneNotifications = _VismToneNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 2, 0)
)
_VismTonePlanMIBConformance_ObjectIdentity = ObjectIdentity
vismTonePlanMIBConformance = _VismTonePlanMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3)
)
_VismTonePlanMIBCompliances_ObjectIdentity = ObjectIdentity
vismTonePlanMIBCompliances = _VismTonePlanMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 1)
)
_VismTonePlanMIBGroups_ObjectIdentity = ObjectIdentity
vismTonePlanMIBGroups = _VismTonePlanMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 2)
)

# Managed Objects groups

vismTonePlanControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 2, 1)
)
vismTonePlanControlGroup.setObjects(
    ("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanCurrentSize")
)
if mibBuilder.loadTexts:
    vismTonePlanControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismTonePlanControlGroup.setDescription("This group contains objects related to control of VISM Tone Plan Table. ")

vismTonePlanTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 2, 2)
)
vismTonePlanTableGroup.setObjects(
      *(("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanEntryStatus"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanProvisionFlag"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanRegionName"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanVersionNumber"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "tonePlanFileName"))
)
if mibBuilder.loadTexts:
    vismTonePlanTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismTonePlanTableGroup.setDescription("This group contains objects related to configuration of VISM Tone Plan. ")

vismConfigToneDetectTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 2, 3)
)
vismConfigToneDetectTableGroup.setObjects(
      *(("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismConfigToneDetectNum"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismEventCode"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismConfigToneDetectRowStatus"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqMaxDeviation"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqMaxPower"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqMinPower"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqPowerTwist"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqMaxDelay"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismMinOnCadence"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismMaxOffCadence"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqNumOfCadenceMatch"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFrequency1"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFrequency2"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqOnCadence"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismFreqOffCadence"))
)
if mibBuilder.loadTexts:
    vismConfigToneDetectTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismConfigToneDetectTableGroup.setDescription("This group contains objects related to configuration of VISM dual frequency detect tones. ")

vismSequentialToneDetectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 2, 4)
)
vismSequentialToneDetectGroup.setObjects(
      *(("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneNumOfFrequencies"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneEventID"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneDurationOfEachTone"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneGapBetweenEachTone"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneDurationDeviation"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneMaximumGapDuration"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneGapDurationDeviation"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFreqDeviation"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqTonePowerLevelCeiling"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqTonePowerLevelFloor"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency1"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency2"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency3"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency4"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency5"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency6"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency7"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency8"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency9"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "seqToneFrequency10"))
)
if mibBuilder.loadTexts:
    vismSequentialToneDetectGroup.setStatus("current")
if mibBuilder.loadTexts:
    vismSequentialToneDetectGroup.setDescription("This group contains objects related to configuration of VISM sequential single frequency tone detection. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

vismTonePlanMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 24, 3, 1, 1)
)
vismTonePlanMIBCompliance.setObjects(
      *(("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismTonePlanControlGroup"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismTonePlanTableGroup"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismConfigToneDetectTableGroup"),
        ("CISCO-WAN-VISM-TONE-PLAN-MIB", "vismSequentialToneDetectGroup"))
)
if mibBuilder.loadTexts:
    vismTonePlanMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vismTonePlanMIBCompliance.setDescription(" The complaince statement for VISM Tone Plan group which implements vismTonePlanGrp MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-VISM-TONE-PLAN-MIB",
    **{"vismTonePlanGrpMIB": vismTonePlanGrpMIB,
       "vismTonePlanGrpMIBObjects": vismTonePlanGrpMIBObjects,
       "vismTonePlan": vismTonePlan,
       "vismTonePlanControlGrp": vismTonePlanControlGrp,
       "tonePlanCurrentSize": tonePlanCurrentSize,
       "vismTonePlanTableGrp": vismTonePlanTableGrp,
       "vismTonePlanTable": vismTonePlanTable,
       "vismTonePlanEntry": vismTonePlanEntry,
       "tonePlanIndex": tonePlanIndex,
       "tonePlanEntryStatus": tonePlanEntryStatus,
       "tonePlanProvisionFlag": tonePlanProvisionFlag,
       "tonePlanRegionName": tonePlanRegionName,
       "tonePlanVersionNumber": tonePlanVersionNumber,
       "tonePlanFileName": tonePlanFileName,
       "vismConfigToneDetectGrp": vismConfigToneDetectGrp,
       "vismConfigToneDetectTable": vismConfigToneDetectTable,
       "vismConfigToneDetectEntry": vismConfigToneDetectEntry,
       "vismConfigToneDetectNum": vismConfigToneDetectNum,
       "vismEventCode": vismEventCode,
       "vismConfigToneDetectRowStatus": vismConfigToneDetectRowStatus,
       "vismFreqMaxDeviation": vismFreqMaxDeviation,
       "vismFreqMaxPower": vismFreqMaxPower,
       "vismFreqMinPower": vismFreqMinPower,
       "vismFreqPowerTwist": vismFreqPowerTwist,
       "vismFreqMaxDelay": vismFreqMaxDelay,
       "vismMinOnCadence": vismMinOnCadence,
       "vismMaxOffCadence": vismMaxOffCadence,
       "vismFreqNumOfCadenceMatch": vismFreqNumOfCadenceMatch,
       "vismFrequency1": vismFrequency1,
       "vismFrequency2": vismFrequency2,
       "vismFreqOnCadence": vismFreqOnCadence,
       "vismFreqOffCadence": vismFreqOffCadence,
       "vismSequentialToneDetectGrp": vismSequentialToneDetectGrp,
       "seqToneNumOfFrequencies": seqToneNumOfFrequencies,
       "seqToneEventID": seqToneEventID,
       "seqToneDurationOfEachTone": seqToneDurationOfEachTone,
       "seqToneGapBetweenEachTone": seqToneGapBetweenEachTone,
       "seqToneDurationDeviation": seqToneDurationDeviation,
       "seqToneMaximumGapDuration": seqToneMaximumGapDuration,
       "seqToneGapDurationDeviation": seqToneGapDurationDeviation,
       "seqToneFreqDeviation": seqToneFreqDeviation,
       "seqTonePowerLevelCeiling": seqTonePowerLevelCeiling,
       "seqTonePowerLevelFloor": seqTonePowerLevelFloor,
       "seqToneFrequency1": seqToneFrequency1,
       "seqToneFrequency2": seqToneFrequency2,
       "seqToneFrequency3": seqToneFrequency3,
       "seqToneFrequency4": seqToneFrequency4,
       "seqToneFrequency5": seqToneFrequency5,
       "seqToneFrequency6": seqToneFrequency6,
       "seqToneFrequency7": seqToneFrequency7,
       "seqToneFrequency8": seqToneFrequency8,
       "seqToneFrequency9": seqToneFrequency9,
       "seqToneFrequency10": seqToneFrequency10,
       "vismToneNotificationPrefix": vismToneNotificationPrefix,
       "vismToneNotifications": vismToneNotifications,
       "vismTonePlanMIBConformance": vismTonePlanMIBConformance,
       "vismTonePlanMIBCompliances": vismTonePlanMIBCompliances,
       "vismTonePlanMIBCompliance": vismTonePlanMIBCompliance,
       "vismTonePlanMIBGroups": vismTonePlanMIBGroups,
       "vismTonePlanControlGroup": vismTonePlanControlGroup,
       "vismTonePlanTableGroup": vismTonePlanTableGroup,
       "vismConfigToneDetectTableGroup": vismConfigToneDetectTableGroup,
       "vismSequentialToneDetectGroup": vismSequentialToneDetectGroup}
)
