# SNMP MIB module (CISCO-WIRELESS-EXP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WIRELESS-EXP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:49 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWirelessExpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52)
)
if mibBuilder.loadTexts:
    ciscoWirelessExpMIB.setRevisions(
        ("2005-12-27 10:03",
         "1999-05-13 20:10")
    )
if mibBuilder.loadTexts:
    ciscoWirelessExpMIB.setLastUpdated("200512271003Z")
if mibBuilder.loadTexts:
    ciscoWirelessExpMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWirelessExpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firestar-sw@cisco.com")
if mibBuilder.loadTexts:
    ciscoWirelessExpMIB.setDescription("This is the MIB Module for the Cisco Wireless Radio Point to Point experimental components. Glossary The following terms are used in the MIB definitions below. Radio Card: The line card that provides the wireless communication features. Radio Link: The bi-directional wireless link that exists between two communicating radio cards. Radio PHY: Represents the transmission characteristics of the Radio Link. RF Unit: The Radio Frequency components and the associated antennas. Radio System: Radio card and RF unit(s). Cisco Wireless Radio Experimental MIB Organization The Cisco Wireless Radio Experimental MIB provides the following management groups : When the draft-ietf-entmib-v2-03.txt gets finalized the Radio Frequency Group will be moved into that MIB. When the CISCO-IMAGE-MIB.my gets updated to include the image capabilities, the Image Group will be migrated into that MIB. When the CISCO-LED-MIB.my becomes available and supports the functionality the LED group needs, the LED group will be migrated into that. o. Radio Frequency Resource Group This contains information about the Radio frequency transmission and reception resources available on the system. This group determines the portions of the radio spectrum at which the radio subsystem can operate. This group in conjunction with the radio PHY group determine the acutal spectrum that gets used for communications. o. Image Group This provides facilities to manage radio line card's firmware image file URL's in router's image repository. It also provides access to the image details. o. LED Group This group provides information about LEDs available on the line card. o. Duplexor Group This group provides information about the Duplexors installed in the RF resources.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwrRadioExpMibObjects_ObjectIdentity = ObjectIdentity
cwrRadioExpMibObjects = _CwrRadioExpMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1)
)
_CwrRadioFreqEntityGroup_ObjectIdentity = ObjectIdentity
cwrRadioFreqEntityGroup = _CwrRadioFreqEntityGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1)
)
_CwrRfEntityTable_Object = MibTable
cwrRfEntityTable = _CwrRfEntityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwrRfEntityTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfEntityTable.setDescription("This table contains information about the radio frequency resources available for use on the system.")
_CwrRfEntityEntry_Object = MibTableRow
cwrRfEntityEntry = _CwrRfEntityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1)
)
cwrRfEntityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-EXP-MIB", "cwrRfEntityIndex"),
)
if mibBuilder.loadTexts:
    cwrRfEntityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfEntityEntry.setDescription("This represents one entry in the cwrRfEntityTable. This table is largely a read only table which provides details on the radio frequency resources available on the system. Physically each RF resource may be realized by one antenna and its associated control hardware. But a single antenna and its associated hardware may act as more than 1 RF resource. A Duplexor is a mechanical device, that acts as a band pass filter when installed in an RF resource. Normally a RF resource is capable of operating over a wide frequency range. To operate at restricted frequencies, the user has to own that part of the frequency spectrum. Since the user may not own parts of the frequency spectrum over which the RF resource may operate, a Duplexor is installed in the RF resource. This restricts the RF resource to operate in the passband defined by the Duplexor. In this table the Duplexor's are identified by an index into the cwrDuplexorTable. It is indexed by the ifIndex and cwrRfEntityIndex.")


class _CwrRfEntityIndex_Type(Integer32):
    """Custom type cwrRfEntityIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrRfEntityIndex_Type.__name__ = "Integer32"
_CwrRfEntityIndex_Object = MibTableColumn
cwrRfEntityIndex = _CwrRfEntityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 1),
    _CwrRfEntityIndex_Type()
)
cwrRfEntityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrRfEntityIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfEntityIndex.setDescription("This object represents the index of this entry in the cwrRfEntityTable.")
_CwrRfSwRevision_Type = Unsigned32
_CwrRfSwRevision_Object = MibTableColumn
cwrRfSwRevision = _CwrRfSwRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 2),
    _CwrRfSwRevision_Type()
)
cwrRfSwRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfSwRevision.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfSwRevision.setDescription("This object represents the software revision number of controlling the RF subsystem.")
_CwrRfAssemblyPartNumberClass_Type = Unsigned32
_CwrRfAssemblyPartNumberClass_Object = MibTableColumn
cwrRfAssemblyPartNumberClass = _CwrRfAssemblyPartNumberClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 3),
    _CwrRfAssemblyPartNumberClass_Type()
)
cwrRfAssemblyPartNumberClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberClass.setDescription("This object represents the assembly part number class of the RF subsystem.")
_CwrRfAssemblyPartNumberBase_Type = Unsigned32
_CwrRfAssemblyPartNumberBase_Object = MibTableColumn
cwrRfAssemblyPartNumberBase = _CwrRfAssemblyPartNumberBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 4),
    _CwrRfAssemblyPartNumberBase_Type()
)
cwrRfAssemblyPartNumberBase.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberBase.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberBase.setDescription("This object represents the assembly part number base of the RF subsystem.")
_CwrRfAssemblyPartNumberVersion_Type = Unsigned32
_CwrRfAssemblyPartNumberVersion_Object = MibTableColumn
cwrRfAssemblyPartNumberVersion = _CwrRfAssemblyPartNumberVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 5),
    _CwrRfAssemblyPartNumberVersion_Type()
)
cwrRfAssemblyPartNumberVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfAssemblyPartNumberVersion.setDescription("This object represents the assembly part number version of the RF subsystem.")
_CwrRfBoardPartNumberClass_Type = Unsigned32
_CwrRfBoardPartNumberClass_Object = MibTableColumn
cwrRfBoardPartNumberClass = _CwrRfBoardPartNumberClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 6),
    _CwrRfBoardPartNumberClass_Type()
)
cwrRfBoardPartNumberClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberClass.setDescription("This object represents the board part number class of the RF subsystem.")
_CwrRfBoardPartNumberBase_Type = Unsigned32
_CwrRfBoardPartNumberBase_Object = MibTableColumn
cwrRfBoardPartNumberBase = _CwrRfBoardPartNumberBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 7),
    _CwrRfBoardPartNumberBase_Type()
)
cwrRfBoardPartNumberBase.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberBase.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberBase.setDescription("This object represents the board part number base of the RF subsystem.")
_CwrRfBoardPartNumberVersion_Type = Unsigned32
_CwrRfBoardPartNumberVersion_Object = MibTableColumn
cwrRfBoardPartNumberVersion = _CwrRfBoardPartNumberVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 8),
    _CwrRfBoardPartNumberVersion_Type()
)
cwrRfBoardPartNumberVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfBoardPartNumberVersion.setDescription("This object represents the board part number version of the RF subsystem.")
_CwrRfBoardRevision_Type = DisplayString
_CwrRfBoardRevision_Object = MibTableColumn
cwrRfBoardRevision = _CwrRfBoardRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 9),
    _CwrRfBoardRevision_Type()
)
cwrRfBoardRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfBoardRevision.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfBoardRevision.setDescription("This object represents the board revision of the RF subsystem.")
_CwrRfSerialNumber_Type = DisplayString
_CwrRfSerialNumber_Object = MibTableColumn
cwrRfSerialNumber = _CwrRfSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 10),
    _CwrRfSerialNumber_Type()
)
cwrRfSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfSerialNumber.setDescription("This object represents the serial number of the RF subsystem.")
_CwrRfManfDate_Type = DateAndTime
_CwrRfManfDate_Object = MibTableColumn
cwrRfManfDate = _CwrRfManfDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 11),
    _CwrRfManfDate_Type()
)
cwrRfManfDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfManfDate.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfManfDate.setDescription("This object represents the manufacturing date of the RF subsystem.")


class _CwrRfVendorId_Type(Integer32):
    """Custom type cwrRfVendorId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CwrRfVendorId_Type.__name__ = "Integer32"
_CwrRfVendorId_Object = MibTableColumn
cwrRfVendorId = _CwrRfVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 12),
    _CwrRfVendorId_Type()
)
cwrRfVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfVendorId.setDescription("This object represents the Radio frequency device vendor ID.")


class _CwrRfDuplexorIndex_Type(Integer32):
    """Custom type cwrRfDuplexorIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrRfDuplexorIndex_Type.__name__ = "Integer32"
_CwrRfDuplexorIndex_Object = MibTableColumn
cwrRfDuplexorIndex = _CwrRfDuplexorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 1, 1, 13),
    _CwrRfDuplexorIndex_Type()
)
cwrRfDuplexorIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfDuplexorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfDuplexorIndex.setDescription("This object represents the index into cwrDuplexorTable. This index identifies the Duplexor associated with this RF resource.")
_CwrIntFreqEntityTable_Object = MibTable
cwrIntFreqEntityTable = _CwrIntFreqEntityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwrIntFreqEntityTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrIntFreqEntityTable.setDescription("This table contains information about the intermediate frequency subsystem on the radio card.")
_CwrIntFreqEntityEntry_Object = MibTableRow
cwrIntFreqEntityEntry = _CwrIntFreqEntityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1)
)
cwrIntFreqEntityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrIntFreqEntityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrIntFreqEntityEntry.setDescription("This represents one entry in the cwrIntFreqEntityTable. This table is largely a read only table which provides details on the intermediate frequency subsystem available on the radio card. It is indexed by the ifIndex.")
_CwrIfAssemblyPartNumberClass_Type = Unsigned32
_CwrIfAssemblyPartNumberClass_Object = MibTableColumn
cwrIfAssemblyPartNumberClass = _CwrIfAssemblyPartNumberClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 1),
    _CwrIfAssemblyPartNumberClass_Type()
)
cwrIfAssemblyPartNumberClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberClass.setDescription("This object represents the assembly part number class of the IF subsystem.")
_CwrIfAssemblyPartNumberBase_Type = Unsigned32
_CwrIfAssemblyPartNumberBase_Object = MibTableColumn
cwrIfAssemblyPartNumberBase = _CwrIfAssemblyPartNumberBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 2),
    _CwrIfAssemblyPartNumberBase_Type()
)
cwrIfAssemblyPartNumberBase.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberBase.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberBase.setDescription("This object represents the assembly part number base of the IF subsystem.")
_CwrIfAssemblyPartNumberVersion_Type = Unsigned32
_CwrIfAssemblyPartNumberVersion_Object = MibTableColumn
cwrIfAssemblyPartNumberVersion = _CwrIfAssemblyPartNumberVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 3),
    _CwrIfAssemblyPartNumberVersion_Type()
)
cwrIfAssemblyPartNumberVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfAssemblyPartNumberVersion.setDescription("This object represents the assembly part number version of the IF subsystem.")
_CwrIfBoardPartNumberClass_Type = Unsigned32
_CwrIfBoardPartNumberClass_Object = MibTableColumn
cwrIfBoardPartNumberClass = _CwrIfBoardPartNumberClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 4),
    _CwrIfBoardPartNumberClass_Type()
)
cwrIfBoardPartNumberClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberClass.setDescription("This object represents the board part number class of the IF subsystem.")
_CwrIfBoardPartNumberBase_Type = Unsigned32
_CwrIfBoardPartNumberBase_Object = MibTableColumn
cwrIfBoardPartNumberBase = _CwrIfBoardPartNumberBase_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 5),
    _CwrIfBoardPartNumberBase_Type()
)
cwrIfBoardPartNumberBase.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberBase.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberBase.setDescription("This object represents the board part number base of the IF subsystem.")
_CwrIfBoardPartNumberVersion_Type = Unsigned32
_CwrIfBoardPartNumberVersion_Object = MibTableColumn
cwrIfBoardPartNumberVersion = _CwrIfBoardPartNumberVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 6),
    _CwrIfBoardPartNumberVersion_Type()
)
cwrIfBoardPartNumberVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfBoardPartNumberVersion.setDescription("This object represents the board part number version of the IF subsystem.")
_CwrIfBoardRevision_Type = DisplayString
_CwrIfBoardRevision_Object = MibTableColumn
cwrIfBoardRevision = _CwrIfBoardRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 7),
    _CwrIfBoardRevision_Type()
)
cwrIfBoardRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfBoardRevision.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfBoardRevision.setDescription("This object represents the board revision of the IF subsystem.")
_CwrIfSerialNumber_Type = DisplayString
_CwrIfSerialNumber_Object = MibTableColumn
cwrIfSerialNumber = _CwrIfSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 8),
    _CwrIfSerialNumber_Type()
)
cwrIfSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfSerialNumber.setDescription("This object represents the serial number of the IF subsystem.")
_CwrIfManfDate_Type = DateAndTime
_CwrIfManfDate_Object = MibTableColumn
cwrIfManfDate = _CwrIfManfDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 9),
    _CwrIfManfDate_Type()
)
cwrIfManfDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfManfDate.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfManfDate.setDescription("This object represents the manufacturing date of the IF subsystem.")


class _CwrIfVendorId_Type(Integer32):
    """Custom type cwrIfVendorId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CwrIfVendorId_Type.__name__ = "Integer32"
_CwrIfVendorId_Object = MibTableColumn
cwrIfVendorId = _CwrIfVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 10),
    _CwrIfVendorId_Type()
)
cwrIfVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfVendorId.setDescription("This object represents the IF vendor ID.")
_CwrIfSwRevision_Type = Unsigned32
_CwrIfSwRevision_Object = MibTableColumn
cwrIfSwRevision = _CwrIfSwRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 1, 2, 1, 11),
    _CwrIfSwRevision_Type()
)
cwrIfSwRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfSwRevision.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfSwRevision.setDescription("This object represents the IF software revision.")
_CwrRadioImageGroup_ObjectIdentity = ObjectIdentity
cwrRadioImageGroup = _CwrRadioImageGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2)
)
_CwrImageTable_Object = MibTable
cwrImageTable = _CwrImageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwrImageTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageTable.setDescription("This table provides facilities to manage the firmware images that the router will use to configure the radio line cards. When images need to be downloaded, the software will search this list starting from the first, for an image whose capabilities match the configuration specified in the cwrRadioBaseTable and the cwrRadioPhyTable and download that image to the appropriate hardware component. Insertion into the table at arbitrary points is not supported. Any new image URL added to this table will be inserted at index 1 only. Also note that an image gets downloaded to the hardware only when when a radio link is administratively enabled.")
_CwrImageEntry_Object = MibTableRow
cwrImageEntry = _CwrImageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1)
)
cwrImageEntry.setIndexNames(
    (0, "CISCO-WIRELESS-EXP-MIB", "cwrImageIndex"),
)
if mibBuilder.loadTexts:
    cwrImageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageEntry.setDescription("This represents one entry in the cwrImageTable.")


class _CwrImageIndex_Type(Integer32):
    """Custom type cwrImageIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrImageIndex_Type.__name__ = "Integer32"
_CwrImageIndex_Object = MibTableColumn
cwrImageIndex = _CwrImageIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 1),
    _CwrImageIndex_Type()
)
cwrImageIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrImageIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageIndex.setDescription("This represents the one entry in this table. It also represents the search order. When images need to be downloaded to the hardware, the images are searched in the order of this index for an image that matches the hardware capabilities and uses it.")


class _CwrImageNameUrl_Type(DisplayString):
    """Custom type cwrImageNameUrl based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CwrImageNameUrl_Type.__name__ = "DisplayString"
_CwrImageNameUrl_Object = MibTableColumn
cwrImageNameUrl = _CwrImageNameUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 2),
    _CwrImageNameUrl_Type()
)
cwrImageNameUrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrImageNameUrl.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageNameUrl.setDescription("This object is the name of the image in the Universal Resource Locator (URL) format. This URL will be used to access the image when needed.")


class _CwrImageState_Type(Integer32):
    """Custom type cwrImageState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("imageInvalid", 1),
          ("imageValid", 2))
    )


_CwrImageState_Type.__name__ = "Integer32"
_CwrImageState_Object = MibTableColumn
cwrImageState = _CwrImageState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 3),
    _CwrImageState_Type()
)
cwrImageState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageState.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageState.setDescription("This represents the state of the image. image_invalid(1): If the image could not be accessed for any reason. image_valid(2) : Image accessible and available for use.")
_CwrImageSize_Type = Unsigned32
_CwrImageSize_Object = MibTableColumn
cwrImageSize = _CwrImageSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 4),
    _CwrImageSize_Type()
)
cwrImageSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageSize.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageSize.setDescription("This represents the size of the image in bytes.")
_CwrImageChipClass_Type = Unsigned32
_CwrImageChipClass_Object = MibTableColumn
cwrImageChipClass = _CwrImageChipClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 5),
    _CwrImageChipClass_Type()
)
cwrImageChipClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageChipClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageChipClass.setDescription("This represents the class of chips onto which this image may be loaded.")
_CwrImageChipType_Type = Unsigned32
_CwrImageChipType_Object = MibTableColumn
cwrImageChipType = _CwrImageChipType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 6),
    _CwrImageChipType_Type()
)
cwrImageChipType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageChipType.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageChipType.setDescription("This represents the download method to use.")
_CwrImageCapability1_Type = Unsigned32
_CwrImageCapability1_Object = MibTableColumn
cwrImageCapability1 = _CwrImageCapability1_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 7),
    _CwrImageCapability1_Type()
)
cwrImageCapability1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageCapability1.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageCapability1.setDescription("This represents a bitmask. The bit mask identifies the capabilities of this image. See also cwrImageCapability2.")
_CwrImageCapability2_Type = Unsigned32
_CwrImageCapability2_Object = MibTableColumn
cwrImageCapability2 = _CwrImageCapability2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 8),
    _CwrImageCapability2_Type()
)
cwrImageCapability2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageCapability2.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageCapability2.setDescription("This represents a bitmask. The bit mask identifies the capabilities of this image in addition to cwrImageCapability1.")
_CwrImageVersion_Type = Unsigned32
_CwrImageVersion_Object = MibTableColumn
cwrImageVersion = _CwrImageVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 9),
    _CwrImageVersion_Type()
)
cwrImageVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageVersion.setDescription("This represents the version number of this image.")


class _CwrImageTag_Type(DisplayString):
    """Custom type cwrImageTag based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CwrImageTag_Type.__name__ = "DisplayString"
_CwrImageTag_Object = MibTableColumn
cwrImageTag = _CwrImageTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 10),
    _CwrImageTag_Type()
)
cwrImageTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImageTag.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageTag.setDescription("This object is the tag string associated with the image. Normally used to trace the source code used to generate this image.")


class _CwrImageOp_Type(Integer32):
    """Custom type cwrImageOp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("nop", 0),
          ("add", 1),
          ("delete", 2),
          ("move", 3))
    )


_CwrImageOp_Type.__name__ = "Integer32"
_CwrImageOp_Object = MibTableColumn
cwrImageOp = _CwrImageOp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 2, 1, 1, 11),
    _CwrImageOp_Type()
)
cwrImageOp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrImageOp.setStatus("current")
if mibBuilder.loadTexts:
    cwrImageOp.setDescription("This object represents the operation to be performed on the identified image. nop(0) - This value will be returned when this object is read. add(1) - Will add the image URL, as the first entry in the image table. delete(2) - Will delete the specified ULR from the image table. move(3) - Will make the image specified by the URL the first entry in the imageTable.")
_CwrRadioLedGroup_ObjectIdentity = ObjectIdentity
cwrRadioLedGroup = _CwrRadioLedGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3)
)
_CwrLedTable_Object = MibTable
cwrLedTable = _CwrLedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cwrLedTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedTable.setDescription("Entity (Light emitting diode) LED information. For each LED on the entity, an entry will exist in this table, describing the location and current status of that LED.")
_CwrLedEntry_Object = MibTableRow
cwrLedEntry = _CwrLedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1)
)
cwrLedEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-WIRELESS-EXP-MIB", "cwrLedIndex"),
)
if mibBuilder.loadTexts:
    cwrLedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedEntry.setDescription("An entry in the table, containing the LED information about the entity. The entPhysicalIndex identifies the entity on which the Led's are present.")


class _CwrLedIndex_Type(Integer32):
    """Custom type cwrLedIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CwrLedIndex_Type.__name__ = "Integer32"
_CwrLedIndex_Object = MibTableColumn
cwrLedIndex = _CwrLedIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 1),
    _CwrLedIndex_Type()
)
cwrLedIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrLedIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedIndex.setDescription("For a given entPhysicalIndex, this index value uniquely identifies an entry in the cwrLedTable.")
_CwrLedName_Type = DisplayString
_CwrLedName_Object = MibTableColumn
cwrLedName = _CwrLedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 2),
    _CwrLedName_Type()
)
cwrLedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLedName.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedName.setDescription("The label of the LED on the physical entity or a textual description to identify the usage of the LED.")


class _CwrLedVerticalPosition_Type(Integer32):
    """Custom type cwrLedVerticalPosition based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CwrLedVerticalPosition_Type.__name__ = "Integer32"
_CwrLedVerticalPosition_Object = MibTableColumn
cwrLedVerticalPosition = _CwrLedVerticalPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 3),
    _CwrLedVerticalPosition_Type()
)
cwrLedVerticalPosition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLedVerticalPosition.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedVerticalPosition.setDescription("The position of the LED in the entity. It is counted from top to bottom.")


class _CwrLedHorizontalPosition_Type(Integer32):
    """Custom type cwrLedHorizontalPosition based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CwrLedHorizontalPosition_Type.__name__ = "Integer32"
_CwrLedHorizontalPosition_Object = MibTableColumn
cwrLedHorizontalPosition = _CwrLedHorizontalPosition_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 4),
    _CwrLedHorizontalPosition_Type()
)
cwrLedHorizontalPosition.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLedHorizontalPosition.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedHorizontalPosition.setDescription("The position of the LED in the entity. It is counted from from left to right.")


class _CwrLedMode_Type(Integer32):
    """Custom type cwrLedMode based on Integer32"""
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
        *(("automatic", 1),
          ("latched", 2),
          ("forceOff", 3),
          ("forceSolidGreen", 4),
          ("forceSolidYellow", 5),
          ("forceBlinkGreen", 6),
          ("forceBlinkYellow", 7),
          ("forceBlinkBoth", 8))
    )


_CwrLedMode_Type.__name__ = "Integer32"
_CwrLedMode_Object = MibTableColumn
cwrLedMode = _CwrLedMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 5),
    _CwrLedMode_Type()
)
cwrLedMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLedMode.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedMode.setDescription("This objects specifies the desired mode of LED updates. automatic(1) and latched(2) are settings used by the software to determine how the LED should be updated. The others are for diagnostic purposes. The LED will be turned on or off as specified by the other (3-8) settings. The modes mean the following: automatic(1): The system updates the LED according to the default settings for that entity. latched(2): Once the LED is turned on, user has to turn it off. This applies only to alarm LEDs. forceOff(3): Force the LED off. forceSolidGreen(4): Force the LED to be solid green in on state. forceSolidYellow(5):Force the LED to be solid Yellow in on state forceBlinkGreen(6): Force the LED to blink in Green. forceBlinkYellow(7):Force the LED to blink in Yellow. forceBlinkBoth(8): Force the LED to blink Yellow and Green alternatively.")


class _CwrLedCurrentColor_Type(Integer32):
    """Custom type cwrLedCurrentColor based on Integer32"""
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
        *(("green", 1),
          ("yellow", 2),
          ("blinkGreen", 3),
          ("blinkYellow", 4),
          ("blinkGreenYellow", 5),
          ("off", 6))
    )


_CwrLedCurrentColor_Type.__name__ = "Integer32"
_CwrLedCurrentColor_Object = MibTableColumn
cwrLedCurrentColor = _CwrLedCurrentColor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 3, 1, 1, 6),
    _CwrLedCurrentColor_Type()
)
cwrLedCurrentColor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLedCurrentColor.setStatus("current")
if mibBuilder.loadTexts:
    cwrLedCurrentColor.setDescription("Indicates the current color of the LED.")
_CwrRadioDuplexorGroup_ObjectIdentity = ObjectIdentity
cwrRadioDuplexorGroup = _CwrRadioDuplexorGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4)
)
_CwrDuplexorTable_Object = MibTable
cwrDuplexorTable = _CwrDuplexorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cwrDuplexorTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorTable.setDescription("This table contains information about the Duplexors available for use on the system.")
_CwrDuplexorEntry_Object = MibTableRow
cwrDuplexorEntry = _CwrDuplexorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1)
)
cwrDuplexorEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-EXP-MIB", "cwrDuplexorIndex"),
)
if mibBuilder.loadTexts:
    cwrDuplexorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorEntry.setDescription("This represents one entry in the cwrDuplexorTable. This table provides details on the Duplexors available on the system. It is indexed by the ifIndex and cwrDuplexorIndex.")


class _CwrDuplexorIndex_Type(Integer32):
    """Custom type cwrDuplexorIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrDuplexorIndex_Type.__name__ = "Integer32"
_CwrDuplexorIndex_Object = MibTableColumn
cwrDuplexorIndex = _CwrDuplexorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 1),
    _CwrDuplexorIndex_Type()
)
cwrDuplexorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrDuplexorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorIndex.setDescription("This object represents the index of this entry in the cwrDuplexorTable.")
_CwrDuplexorCiscoPartNumber_Type = DisplayString
_CwrDuplexorCiscoPartNumber_Object = MibTableColumn
cwrDuplexorCiscoPartNumber = _CwrDuplexorCiscoPartNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 2),
    _CwrDuplexorCiscoPartNumber_Type()
)
cwrDuplexorCiscoPartNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorCiscoPartNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorCiscoPartNumber.setDescription("This object represents the Cisco part number for this Duplexor.")
_CwrDuplexorLoPassbandRange_Type = DisplayString
_CwrDuplexorLoPassbandRange_Object = MibTableColumn
cwrDuplexorLoPassbandRange = _CwrDuplexorLoPassbandRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 3),
    _CwrDuplexorLoPassbandRange_Type()
)
cwrDuplexorLoPassbandRange.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorLoPassbandRange.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorLoPassbandRange.setDescription("This object represents the low frequency range that this Duplexor will pass through without any attenuation. All low frequencies outside this range will be attenuated to a level such that an RF resource that uses this Duplexor will be unable to transmit or receive those frequencies.")
_CwrDuplexorHiPassbandRange_Type = DisplayString
_CwrDuplexorHiPassbandRange_Object = MibTableColumn
cwrDuplexorHiPassbandRange = _CwrDuplexorHiPassbandRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 4),
    _CwrDuplexorHiPassbandRange_Type()
)
cwrDuplexorHiPassbandRange.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorHiPassbandRange.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorHiPassbandRange.setDescription("This object represents the high frequency range that this Duplexor will pass through without any attenuation. All high frequencies outside this range will be attenuated to a level such that an RF resource that uses this Duplexor will be unable to transmit or receive those frequencies.")


class _CwrDuplexorReceivePassband_Type(Integer32):
    """Custom type cwrDuplexorReceivePassband based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loPassband", 1),
          ("hiPassband", 2))
    )


_CwrDuplexorReceivePassband_Type.__name__ = "Integer32"
_CwrDuplexorReceivePassband_Object = MibTableColumn
cwrDuplexorReceivePassband = _CwrDuplexorReceivePassband_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 5),
    _CwrDuplexorReceivePassband_Type()
)
cwrDuplexorReceivePassband.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorReceivePassband.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorReceivePassband.setDescription("This object indicates which of the two passbands are being used to receive transmissions. The RF Resource can receive on either of the duplexor passbands. loPassband(1) - The RF Resource is receiving on a frequency within the range identified by cwrDuplexorLoPassbandRange. hiPassband(2) - The RF Resource is receiving on a frequency within the range identified by cwrDuplexorHiPassbandRange.")
_CwrDuplexorCLEICode_Type = DisplayString
_CwrDuplexorCLEICode_Object = MibTableColumn
cwrDuplexorCLEICode = _CwrDuplexorCLEICode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 6),
    _CwrDuplexorCLEICode_Type()
)
cwrDuplexorCLEICode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorCLEICode.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorCLEICode.setDescription("The CLEI code for this Duplexor.")
_CwrDuplexorVendorName_Type = DisplayString
_CwrDuplexorVendorName_Object = MibTableColumn
cwrDuplexorVendorName = _CwrDuplexorVendorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 7),
    _CwrDuplexorVendorName_Type()
)
cwrDuplexorVendorName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorVendorName.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorVendorName.setDescription("The Vendor Name for this Duplexor.")
_CwrDuplexorSerialNumber_Type = DisplayString
_CwrDuplexorSerialNumber_Object = MibTableColumn
cwrDuplexorSerialNumber = _CwrDuplexorSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 1, 4, 1, 1, 8),
    _CwrDuplexorSerialNumber_Type()
)
cwrDuplexorSerialNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrDuplexorSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrDuplexorSerialNumber.setDescription("The Serial number of this Duplexor.")
_CwrRadioExpConformance_ObjectIdentity = ObjectIdentity
cwrRadioExpConformance = _CwrRadioExpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2)
)
_CwrRadioExpCompliances_ObjectIdentity = ObjectIdentity
cwrRadioExpCompliances = _CwrRadioExpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 1)
)
_CwrRadioExpGroups_ObjectIdentity = ObjectIdentity
cwrRadioExpGroups = _CwrRadioExpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 2)
)

# Managed Objects groups

cwrComplianceRadioRFGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 2, 1)
)
cwrComplianceRadioRFGroup.setObjects(
      *(("CISCO-WIRELESS-EXP-MIB", "cwrRfSwRevision"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfAssemblyPartNumberClass"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfAssemblyPartNumberBase"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfAssemblyPartNumberVersion"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfBoardPartNumberClass"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfBoardPartNumberBase"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfBoardPartNumberVersion"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfBoardRevision"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfSerialNumber"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfManfDate"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfVendorId"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrRfDuplexorIndex"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfAssemblyPartNumberClass"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfAssemblyPartNumberBase"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfAssemblyPartNumberVersion"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfBoardPartNumberClass"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfBoardPartNumberBase"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfBoardPartNumberVersion"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfBoardRevision"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfSerialNumber"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfManfDate"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfVendorId"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrIfSwRevision"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioRFGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioRFGroup.setDescription("Group of objects implemented in the point to point wireless system for managing the Radio Frequency resources on the link.")

cwrComplianceRadioImageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 2, 2)
)
cwrComplianceRadioImageGroup.setObjects(
      *(("CISCO-WIRELESS-EXP-MIB", "cwrImageNameUrl"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageState"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageSize"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageChipType"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageChipClass"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageCapability1"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageCapability2"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageVersion"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageTag"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrImageOp"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioImageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioImageGroup.setDescription("Group of objects implemented in the point to point wireless system for managing images related to the point-to-point wireless firmware.")

cwrComplianceRadioLEDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 2, 3)
)
cwrComplianceRadioLEDGroup.setObjects(
      *(("CISCO-WIRELESS-EXP-MIB", "cwrLedName"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrLedVerticalPosition"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrLedHorizontalPosition"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrLedMode"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrLedCurrentColor"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioLEDGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioLEDGroup.setDescription("Group of objects implemented in the point to point wireless card to provide information about the LEDs on the card.")

cwrComplianceRadioDuplexorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 2, 4)
)
cwrComplianceRadioDuplexorGroup.setObjects(
      *(("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorCiscoPartNumber"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorLoPassbandRange"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorHiPassbandRange"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorReceivePassband"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorCLEICode"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorVendorName"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrDuplexorSerialNumber"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioDuplexorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioDuplexorGroup.setDescription("Group of objects implemented in the point to point wireless card to provide information about the duplexor's in the system.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwrRadioExpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 52, 2, 1, 1)
)
cwrRadioExpCompliance.setObjects(
      *(("CISCO-WIRELESS-EXP-MIB", "cwrComplianceRadioRFGroup"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrComplianceRadioImageGroup"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrComplianceRadioLEDGroup"),
        ("CISCO-WIRELESS-EXP-MIB", "cwrComplianceRadioDuplexorGroup"))
)
if mibBuilder.loadTexts:
    cwrRadioExpCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrRadioExpCompliance.setDescription("The compliance statement for Point to Point wireless interface devices compliant to Cisco Systems Inc. specification.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WIRELESS-EXP-MIB",
    **{"ciscoWirelessExpMIB": ciscoWirelessExpMIB,
       "cwrRadioExpMibObjects": cwrRadioExpMibObjects,
       "cwrRadioFreqEntityGroup": cwrRadioFreqEntityGroup,
       "cwrRfEntityTable": cwrRfEntityTable,
       "cwrRfEntityEntry": cwrRfEntityEntry,
       "cwrRfEntityIndex": cwrRfEntityIndex,
       "cwrRfSwRevision": cwrRfSwRevision,
       "cwrRfAssemblyPartNumberClass": cwrRfAssemblyPartNumberClass,
       "cwrRfAssemblyPartNumberBase": cwrRfAssemblyPartNumberBase,
       "cwrRfAssemblyPartNumberVersion": cwrRfAssemblyPartNumberVersion,
       "cwrRfBoardPartNumberClass": cwrRfBoardPartNumberClass,
       "cwrRfBoardPartNumberBase": cwrRfBoardPartNumberBase,
       "cwrRfBoardPartNumberVersion": cwrRfBoardPartNumberVersion,
       "cwrRfBoardRevision": cwrRfBoardRevision,
       "cwrRfSerialNumber": cwrRfSerialNumber,
       "cwrRfManfDate": cwrRfManfDate,
       "cwrRfVendorId": cwrRfVendorId,
       "cwrRfDuplexorIndex": cwrRfDuplexorIndex,
       "cwrIntFreqEntityTable": cwrIntFreqEntityTable,
       "cwrIntFreqEntityEntry": cwrIntFreqEntityEntry,
       "cwrIfAssemblyPartNumberClass": cwrIfAssemblyPartNumberClass,
       "cwrIfAssemblyPartNumberBase": cwrIfAssemblyPartNumberBase,
       "cwrIfAssemblyPartNumberVersion": cwrIfAssemblyPartNumberVersion,
       "cwrIfBoardPartNumberClass": cwrIfBoardPartNumberClass,
       "cwrIfBoardPartNumberBase": cwrIfBoardPartNumberBase,
       "cwrIfBoardPartNumberVersion": cwrIfBoardPartNumberVersion,
       "cwrIfBoardRevision": cwrIfBoardRevision,
       "cwrIfSerialNumber": cwrIfSerialNumber,
       "cwrIfManfDate": cwrIfManfDate,
       "cwrIfVendorId": cwrIfVendorId,
       "cwrIfSwRevision": cwrIfSwRevision,
       "cwrRadioImageGroup": cwrRadioImageGroup,
       "cwrImageTable": cwrImageTable,
       "cwrImageEntry": cwrImageEntry,
       "cwrImageIndex": cwrImageIndex,
       "cwrImageNameUrl": cwrImageNameUrl,
       "cwrImageState": cwrImageState,
       "cwrImageSize": cwrImageSize,
       "cwrImageChipClass": cwrImageChipClass,
       "cwrImageChipType": cwrImageChipType,
       "cwrImageCapability1": cwrImageCapability1,
       "cwrImageCapability2": cwrImageCapability2,
       "cwrImageVersion": cwrImageVersion,
       "cwrImageTag": cwrImageTag,
       "cwrImageOp": cwrImageOp,
       "cwrRadioLedGroup": cwrRadioLedGroup,
       "cwrLedTable": cwrLedTable,
       "cwrLedEntry": cwrLedEntry,
       "cwrLedIndex": cwrLedIndex,
       "cwrLedName": cwrLedName,
       "cwrLedVerticalPosition": cwrLedVerticalPosition,
       "cwrLedHorizontalPosition": cwrLedHorizontalPosition,
       "cwrLedMode": cwrLedMode,
       "cwrLedCurrentColor": cwrLedCurrentColor,
       "cwrRadioDuplexorGroup": cwrRadioDuplexorGroup,
       "cwrDuplexorTable": cwrDuplexorTable,
       "cwrDuplexorEntry": cwrDuplexorEntry,
       "cwrDuplexorIndex": cwrDuplexorIndex,
       "cwrDuplexorCiscoPartNumber": cwrDuplexorCiscoPartNumber,
       "cwrDuplexorLoPassbandRange": cwrDuplexorLoPassbandRange,
       "cwrDuplexorHiPassbandRange": cwrDuplexorHiPassbandRange,
       "cwrDuplexorReceivePassband": cwrDuplexorReceivePassband,
       "cwrDuplexorCLEICode": cwrDuplexorCLEICode,
       "cwrDuplexorVendorName": cwrDuplexorVendorName,
       "cwrDuplexorSerialNumber": cwrDuplexorSerialNumber,
       "cwrRadioExpConformance": cwrRadioExpConformance,
       "cwrRadioExpCompliances": cwrRadioExpCompliances,
       "cwrRadioExpCompliance": cwrRadioExpCompliance,
       "cwrRadioExpGroups": cwrRadioExpGroups,
       "cwrComplianceRadioRFGroup": cwrComplianceRadioRFGroup,
       "cwrComplianceRadioImageGroup": cwrComplianceRadioImageGroup,
       "cwrComplianceRadioLEDGroup": cwrComplianceRadioLEDGroup,
       "cwrComplianceRadioDuplexorGroup": cwrComplianceRadioDuplexorGroup}
)
