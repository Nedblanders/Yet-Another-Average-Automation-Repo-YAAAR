# SNMP MIB module (CISCO-LICENSE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LICENSE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:48 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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

(AutonomousType,
 DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoLicenseMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359)
)
if mibBuilder.loadTexts:
    ciscoLicenseMIB.setRevisions(
        ("2004-01-31 00:00",
         "2003-06-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLicenseMIB.setLastUpdated("200401310000Z")
if mibBuilder.loadTexts:
    ciscoLicenseMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLicenseMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com ")
if mibBuilder.loadTexts:
    ciscoLicenseMIB.setDescription("This MIB module provides objects to view the features and services that are licensed to run on a system (usually a network entity), and an inventory of the licenses for these features and services. The inventory of the licenses is kept in a license pool which is a repository of the installed licenses. This MIB does not provide any object to facilitate the installation or addition of licenses in the license pool. The licenses are used to perform specific services, and are used by, but not limited to, the physical entities. The meaningful entities which can use licenses to perform specific services include: module(9), or chassis(3) as defined in RFC 2737. As an example, some of the services/features that can be licensed include (but not limited to) the following : - Single Service. Only one of: ATM, FR, or CES (Circuit Emulation Service). - Multi Service. More than one of: ATM, FR, or CES. - IMA (Inverse Multiplexing over ATM). - MFR (Multilink Frame Relay). - Channelization. As an example of implementation, all licenses can be kept in the license pool owned by a chassis, while licenseable services are performed by service modules plugged into that chassis. In order to provide licenseable services/features, the service modules use/consume appropriate licenses from the license pool owned by the chassis. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class LicenseType(TextualConvention, Integer32):
    status = "current"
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
              11)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("none", 2),
          ("reserved", 3),
          ("singleService", 4),
          ("multiService", 5),
          ("channelization", 6),
          ("ima", 7),
          ("mfr", 8),
          ("rateControl", 9),
          ("multilink", 10),
          ("ppp", 11))
    )

    if mibBuilder.loadTexts:
        description = "This defines a licenseable feature: unknown(1) The license type can not be determined. none(2) No license is granted for any licenseable feature/service. reserved(3) This is special restricted license. singleService(4) Only one of following services: ATM, FR (FrameRelay), or CES (Circuit emulation service). multiService(5) More than one of: ATM, FR, CES. channelization (6) Channelization. ima(7) Inverse multiplexing over ATM. mfr(8) Multilink Frame Relay. rateControl(9) Rate-Control (Cisco Foresight and/or ABR). multilink(10) Multilink features such as: Inverse Multiplexing over ATM (IMA), Multilink Frame Relay (MFR). ppp(11) Point-to-point protocols (PPP), such as: Multilink Point-to-point Protocol(MLPPP), PPP Multiplexing (PPPMux). "


# MIB Managed Objects in the order of their OIDs

_CelMIBNotifications_ObjectIdentity = ObjectIdentity
celMIBNotifications = _CelMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 0)
)
_CelMIBObjects_ObjectIdentity = ObjectIdentity
celMIBObjects = _CelMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1)
)
_CelGeneral_ObjectIdentity = ObjectIdentity
celGeneral = _CelGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1)
)
_CelLicenseConfigHistoryTable_Object = MibTable
celLicenseConfigHistoryTable = _CelLicenseConfigHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1)
)
if mibBuilder.loadTexts:
    celLicenseConfigHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigHistoryTable.setDescription("This table keeps track of the license installation history. Each time licenses are installed, a record is made in one of the entries in this table. When licensed features are applicable to physical entities, this table contains entries showing various licenseable vendor-specific hardware entities represented by the object celLicenseEntityVendorType, the corresponding license serial numbers (if any), and license update time-stamp, and license update sequence numbers. When licensed features are not applicable to a physical entity, the object celLicenseEntityVendorType is set to NULL. Each time a new entry is made in this table, the total number of installed licenses is updated in the table celPoolLicenseTable in the appropriate entry. If the necessary entry in the table celPoolLicenseTable does not exist, it is created. The implementations may choose to implement the table in circular fashion by limiting the number of entries in the table. In this case the oldest entry is overwritten by the latest. The object celLicenseConfigHistoryIndex always increase monotonically and indicates how many times the licenses have been installed. ")
_CelLicenseConfigHistoryEntry_Object = MibTableRow
celLicenseConfigHistoryEntry = _CelLicenseConfigHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1)
)
celLicenseConfigHistoryEntry.setIndexNames(
    (0, "CISCO-LICENSE-MIB", "celLicenseConfigIndex"),
)
if mibBuilder.loadTexts:
    celLicenseConfigHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigHistoryEntry.setDescription("An entry in ceLicenseConfigHistoryTable. Each entry contains objects showing: reference to the vendor-specific hardware (if applicable), the license serial number, and license update time-stamp, the license update sequence number. ")


class _CelLicenseConfigIndex_Type(Unsigned32):
    """Custom type celLicenseConfigIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CelLicenseConfigIndex_Type.__name__ = "Unsigned32"
_CelLicenseConfigIndex_Object = MibTableColumn
celLicenseConfigIndex = _CelLicenseConfigIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 1),
    _CelLicenseConfigIndex_Type()
)
celLicenseConfigIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celLicenseConfigIndex.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigIndex.setDescription("A unique running value greater than 0, used as index into the table. The values of this index are assigned contiguously starting normally from 1. ")
_CelLicenseEntityVendorType_Type = AutonomousType
_CelLicenseEntityVendorType_Object = MibTableColumn
celLicenseEntityVendorType = _CelLicenseEntityVendorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 2),
    _CelLicenseEntityVendorType_Type()
)
celLicenseEntityVendorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseEntityVendorType.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseEntityVendorType.setDescription("This represents vendor-specific hardware type of a physical entity which can use one or more licenses to provide licensed services or features. If no vendor-specific registration identifier exists for this object, or the value is unknown by this agent, then the value { 0 0 } is returned. ")


class _CelLicenseSerialNumber_Type(SnmpAdminString):
    """Custom type celLicenseSerialNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelLicenseSerialNumber_Type.__name__ = "SnmpAdminString"
_CelLicenseSerialNumber_Object = MibTableColumn
celLicenseSerialNumber = _CelLicenseSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 3),
    _CelLicenseSerialNumber_Type()
)
celLicenseSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseSerialNumber.setDescription("A textual representation of the license serial number, if any. Value contained in this object is optional, and if not used, it should be zero length string. ")


class _CelLicenseInstallEntitySerNum_Type(SnmpAdminString):
    """Custom type celLicenseInstallEntitySerNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelLicenseInstallEntitySerNum_Type.__name__ = "SnmpAdminString"
_CelLicenseInstallEntitySerNum_Object = MibTableColumn
celLicenseInstallEntitySerNum = _CelLicenseInstallEntitySerNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 4),
    _CelLicenseInstallEntitySerNum_Type()
)
celLicenseInstallEntitySerNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseInstallEntitySerNum.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseInstallEntitySerNum.setDescription("A textual representation of the serial number of the physical entity (if applicable) from where the license installation took place. Value contained in this object is optional, and if not used, it should be zero length string. ")
_CelLicenseUpdateTimeStamp_Type = DateAndTime
_CelLicenseUpdateTimeStamp_Object = MibTableColumn
celLicenseUpdateTimeStamp = _CelLicenseUpdateTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 5),
    _CelLicenseUpdateTimeStamp_Type()
)
celLicenseUpdateTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseUpdateTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseUpdateTimeStamp.setDescription("This represents the time-stamp when the licenses, usable by the corresponding vendor-specific hardware, were upgraded or modified. ")
_CelLicenseConfigHistoryIndex_Type = Counter32
_CelLicenseConfigHistoryIndex_Object = MibTableColumn
celLicenseConfigHistoryIndex = _CelLicenseConfigHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 6),
    _CelLicenseConfigHistoryIndex_Type()
)
celLicenseConfigHistoryIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseConfigHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigHistoryIndex.setDescription("This value shows the license update sequence number recorded in the license pool. Each time licenses are updated or installed, this object is incremented. If the table size is limited and circular, this number may be different from the running index celLicenseConfigIndex. This value is greater than zero. ")
_CelLicenseUpdateSequenceNum_Type = Counter32
_CelLicenseUpdateSequenceNum_Object = MibTableColumn
celLicenseUpdateSequenceNum = _CelLicenseUpdateSequenceNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 7),
    _CelLicenseUpdateSequenceNum_Type()
)
celLicenseUpdateSequenceNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseUpdateSequenceNum.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseUpdateSequenceNum.setDescription("This value shows the license update sequence number as contained in the license itself. Each time licenses are updated or installed, this object is assigned the sequence number that is a part of the license being installed. Depending upon the implementation, it serves the purpose of preventing the reuse of an already installed license, especially when that license is applied in additive mode. When an attempt is made to update/install the licenses, the implementation may allow update only if the new license's sequence number is greater than the last installed license sequence number. If the license update/installation is successful, this object reflects the new license sequence number and can be used to detect if attempt is being made to reuse a previous license. This value is greater than zero. ")


class _CelLicenseUpdateMethod_Type(SnmpAdminString):
    """Custom type celLicenseUpdateMethod based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CelLicenseUpdateMethod_Type.__name__ = "SnmpAdminString"
_CelLicenseUpdateMethod_Object = MibTableColumn
celLicenseUpdateMethod = _CelLicenseUpdateMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 1, 1, 8),
    _CelLicenseUpdateMethod_Type()
)
celLicenseUpdateMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseUpdateMethod.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseUpdateMethod.setDescription("Use of this object is implementation dependent. A textual short description explaining how this entry was updated in this table. If not used, it should be zero length string. ")
_CelLicenseConfigDetailTable_Object = MibTable
celLicenseConfigDetailTable = _CelLicenseConfigDetailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 2)
)
if mibBuilder.loadTexts:
    celLicenseConfigDetailTable.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigDetailTable.setDescription("For each entry in the table celLicenseConfigHistoryTable, this table expands the information showing the installed type of license, and the number of licenses. There may be more than one entries corresponding to a single entry in the table celLicenseConfigHistoryTable One of the indicies of this table is celLicenseConfigIndex which is the index into the table celLicenseConfigHistoryTable. ")
_CelLicenseConfigDetailEntry_Object = MibTableRow
celLicenseConfigDetailEntry = _CelLicenseConfigDetailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 2, 1)
)
celLicenseConfigDetailEntry.setIndexNames(
    (0, "CISCO-LICENSE-MIB", "celLicenseConfigIndex"),
    (0, "CISCO-LICENSE-MIB", "celLicenseConfigType"),
)
if mibBuilder.loadTexts:
    celLicenseConfigDetailEntry.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigDetailEntry.setDescription("An entry in celLicenseConfigDetailTable. Each entry contains objects showing: license type celLicenseConfigType, and the corresponding number of licenses celLicenseConfigNumber. ")
_CelLicenseConfigType_Type = LicenseType
_CelLicenseConfigType_Object = MibTableColumn
celLicenseConfigType = _CelLicenseConfigType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 2, 1, 1),
    _CelLicenseConfigType_Type()
)
celLicenseConfigType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celLicenseConfigType.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigType.setDescription("This represents one of the the license types corresponding to the entry indexed by celLicenseConfigIndex in the table celLicenseConfigHistoryTable. ")


class _CelLicenseTypeDescr_Type(SnmpAdminString):
    """Custom type celLicenseTypeDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelLicenseTypeDescr_Type.__name__ = "SnmpAdminString"
_CelLicenseTypeDescr_Object = MibTableColumn
celLicenseTypeDescr = _CelLicenseTypeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 2, 1, 2),
    _CelLicenseTypeDescr_Type()
)
celLicenseTypeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseTypeDescr.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseTypeDescr.setDescription("A textual representation of the licensable feature. Value contained in this object is optional, and if not used, it should be zero length string. ")


class _CelLicenseConfigCount_Type(Unsigned32):
    """Custom type celLicenseConfigCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CelLicenseConfigCount_Type.__name__ = "Unsigned32"
_CelLicenseConfigCount_Object = MibTableColumn
celLicenseConfigCount = _CelLicenseConfigCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 2, 1, 3),
    _CelLicenseConfigCount_Type()
)
celLicenseConfigCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celLicenseConfigCount.setStatus("current")
if mibBuilder.loadTexts:
    celLicenseConfigCount.setDescription("Number of licenses of the type celLicenseConfigType. This represents the count of installed licenses represented by the entry with index celLicenseConfigIndex in the table celLicenseConfigHistoryTable. ")
_CelPoolLicenseTable_Object = MibTable
celPoolLicenseTable = _CelPoolLicenseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3)
)
if mibBuilder.loadTexts:
    celPoolLicenseTable.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseTable.setDescription("This table contains the inventory of installed licenses and completely defines the license pool owned by the SNMP agent implementing this table. These licenses can be used by the appropriate entities (physical or otherwise) to which these licenses are applicable. ")
_CelPoolLicenseEntry_Object = MibTableRow
celPoolLicenseEntry = _CelPoolLicenseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1)
)
celPoolLicenseEntry.setIndexNames(
    (0, "CISCO-LICENSE-MIB", "celPoolLicenseIndex"),
)
if mibBuilder.loadTexts:
    celPoolLicenseEntry.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseEntry.setDescription("An entry in the table celPoolLicenseTable. When licensed features are applicable to physical entities, the entry contains a licenseable vendor-specific hardware type, corresponding licensed service or feature represented by celPoolLicenseType, total installed number of licenses of this type, already used number of license of this type, and the maximum allowed usage of this type of licenses by an entity of the type celPoolLicenseEntityVendorType. When licensed features are not applicable to a physical entity, the object celPoolLicenseEntityVendorType is set to to NULL. Preferably, implementations should have a single entry corresponding to the pair celPoolLicenseEntityVendorType and celPoolLicenseType, by keeping only the total of the other objects. This keeps the table size small without losing any useful data. ")


class _CelPoolLicenseIndex_Type(Unsigned32):
    """Custom type celPoolLicenseIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CelPoolLicenseIndex_Type.__name__ = "Unsigned32"
_CelPoolLicenseIndex_Object = MibTableColumn
celPoolLicenseIndex = _CelPoolLicenseIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 1),
    _CelPoolLicenseIndex_Type()
)
celPoolLicenseIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celPoolLicenseIndex.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseIndex.setDescription("A unique running value greater than 0, used as index into the table. The values of this index are assigned contiguously starting from 1. ")
_CelPoolLicenseEntityVendorType_Type = AutonomousType
_CelPoolLicenseEntityVendorType_Object = MibTableColumn
celPoolLicenseEntityVendorType = _CelPoolLicenseEntityVendorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 2),
    _CelPoolLicenseEntityVendorType_Type()
)
celPoolLicenseEntityVendorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPoolLicenseEntityVendorType.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseEntityVendorType.setDescription("This represents vendor-specific hardware type of a physical entity which can use one or more licenses to provide licensed services or features. If no vendor-specific registration identifier exists for this object, or the value is unknown by this agent, then the value { 0 0 } is returned. ")
_CelPoolLicenseType_Type = LicenseType
_CelPoolLicenseType_Object = MibTableColumn
celPoolLicenseType = _CelPoolLicenseType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 3),
    _CelPoolLicenseType_Type()
)
celPoolLicenseType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPoolLicenseType.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseType.setDescription("This represents a useable license type. ")
_CelPoolLicensesInstalled_Type = Gauge32
_CelPoolLicensesInstalled_Object = MibTableColumn
celPoolLicensesInstalled = _CelPoolLicensesInstalled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 4),
    _CelPoolLicensesInstalled_Type()
)
celPoolLicensesInstalled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPoolLicensesInstalled.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicensesInstalled.setDescription("Total number of licenses of the type celPoolLicenseType at a given time in the license pool. This number changes as a result of installation of licenses of the type celPoolLicenseType. ")
_CelPoolLicensesInUse_Type = Gauge32
_CelPoolLicensesInUse_Object = MibTableColumn
celPoolLicensesInUse = _CelPoolLicensesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 5),
    _CelPoolLicensesInUse_Type()
)
celPoolLicensesInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPoolLicensesInUse.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicensesInUse.setDescription("Number of used up licenses of the type celPoolLicenseType. Each time a license is used up by the appropriate entity (physical or otherwise), this number is incremented. Similarly, when a license is released back to the license pool, this number decrements. Difference between celPoolLicensesInstalled and this object is the number of licenses still available for use. Depending upon the implementation and the system operational considerations, it is possible that at a given time, this object has a value greater than celPoolLicensesInstalled. This indicates over-subscription to the licenses. The implementation may choose to disallow such situation or treat this situation as temporary and allow the system operation to continue until the implementation specific time period. In this case, more licenses of this type must be installed in the license pool to avoid disruption of the services. ")
_CelPoolLicenseMaxUsage_Type = Gauge32
_CelPoolLicenseMaxUsage_Object = MibTableColumn
celPoolLicenseMaxUsage = _CelPoolLicenseMaxUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 3, 1, 6),
    _CelPoolLicenseMaxUsage_Type()
)
celPoolLicenseMaxUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPoolLicenseMaxUsage.setStatus("current")
if mibBuilder.loadTexts:
    celPoolLicenseMaxUsage.setDescription("The value represented by this object specifies the maximum number of the licenses of type celPoolLicenseType which can be allowed for use by the corresponding entity type (physical or otherwise). As an example of usage of this object, if the entity of corresponding type attempts to use more licenses than this value, it is considered an error. ")
_CelInUseLicenseTable_Object = MibTable
celInUseLicenseTable = _CelInUseLicenseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4)
)
if mibBuilder.loadTexts:
    celInUseLicenseTable.setStatus("current")
if mibBuilder.loadTexts:
    celInUseLicenseTable.setDescription("This table contains entries showing the entities (physical or otherwise) that are using up licenses, and the number and type of licenses in use. For example, if a service module is consuming certain type of licenses from the license pool, an entry corresponding to that module will exist in this table and will show the number and type licenses being used. An entry in this table is automatically created as soon as an appropriate entity starts using one or more licenses of the type celInUseLicenseType. The object celInUseLicenses can increase or decrease any time the number of in-use licenses changes. As soon as the value of the object celInUseLicenses reduces to the value 0, the corresponding entry is deleted automatically. ")
_CelInUseLicenseEntry_Object = MibTableRow
celInUseLicenseEntry = _CelInUseLicenseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1)
)
celInUseLicenseEntry.setIndexNames(
    (0, "CISCO-LICENSE-MIB", "celInUseSlotIndex"),
    (0, "CISCO-LICENSE-MIB", "celInUseLicenseType"),
)
if mibBuilder.loadTexts:
    celInUseLicenseEntry.setStatus("current")
if mibBuilder.loadTexts:
    celInUseLicenseEntry.setDescription("Entry containing a licenseable service/feature being used by an entity (physical or otherwise), and the number of instances of this license type. ")


class _CelInUseSlotIndex_Type(Integer32):
    """Custom type celInUseSlotIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CelInUseSlotIndex_Type.__name__ = "Integer32"
_CelInUseSlotIndex_Object = MibTableColumn
celInUseSlotIndex = _CelInUseSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 1),
    _CelInUseSlotIndex_Type()
)
celInUseSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celInUseSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    celInUseSlotIndex.setDescription("A unique running value used as index into the table. When not 0, this index is interpreted as the slot number (within the chassis) containing the entity that is using licenses. If corresponding entPhysicalIndex (RFC 2737) exists for this slot, celEntPhysicalIndex contains its value. When it is 0, it can be interpreted as a reference to all non-physical entities which can use licenses and which do hot have entPhysicalIndex. In such cases the object celEntPhysicalIndex is also set to 0. In addition, when referring to a physical entity for which a slot is non meaningful, but entPhysicalIndex exists, this index has a value 0 and the object celEntPhysicalIndex contains the corresponding value of entPhysicalIndex. ")
_CelInUseLicenseType_Type = LicenseType
_CelInUseLicenseType_Object = MibTableColumn
celInUseLicenseType = _CelInUseLicenseType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 2),
    _CelInUseLicenseType_Type()
)
celInUseLicenseType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celInUseLicenseType.setStatus("current")
if mibBuilder.loadTexts:
    celInUseLicenseType.setDescription("This represents a license type being used by the entity (physical or otherwise). ")
_CelEntPhysicalIndex_Type = EntPhysicalIndexOrZero
_CelEntPhysicalIndex_Object = MibTableColumn
celEntPhysicalIndex = _CelEntPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 3),
    _CelEntPhysicalIndex_Type()
)
celEntPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celEntPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    celEntPhysicalIndex.setDescription("When its value is not 0, it represents entPhysicalIndex for the physical entity which is using up license/licenses. When it is 0, it represents all entities (most likly non- physical) which do not have implementation in the entity MIB (RFC 2737). ")


class _CelInUseLicenseDescr_Type(SnmpAdminString):
    """Custom type celInUseLicenseDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelInUseLicenseDescr_Type.__name__ = "SnmpAdminString"
_CelInUseLicenseDescr_Object = MibTableColumn
celInUseLicenseDescr = _CelInUseLicenseDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 4),
    _CelInUseLicenseDescr_Type()
)
celInUseLicenseDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celInUseLicenseDescr.setStatus("current")
if mibBuilder.loadTexts:
    celInUseLicenseDescr.setDescription("A textual representation of the licensable feature. Value contained in this object is optional, and if not used, it should be zero length string. ")


class _CelInUseLicenses_Type(Gauge32):
    """Custom type celInUseLicenses based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CelInUseLicenses_Type.__name__ = "Gauge32"
_CelInUseLicenses_Object = MibTableColumn
celInUseLicenses = _CelInUseLicenses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 5),
    _CelInUseLicenses_Type()
)
celInUseLicenses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celInUseLicenses.setStatus("current")
if mibBuilder.loadTexts:
    celInUseLicenses.setDescription("Number of licenses of type celInUseLicenseType being used by this physical entity (represented by entPhysicalIndex) at this time. These licenses are obtained from the license pool represented by the table celPoolLicenseTable. Therefore, the value of the object celPoolLicensesInUse, corresponding to relevant license and the vendor-specific hardware type, increases or decreases when the value of this object increases or decreases. ")


class _CelNeededLicenses_Type(Gauge32):
    """Custom type celNeededLicenses based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CelNeededLicenses_Type.__name__ = "Gauge32"
_CelNeededLicenses_Object = MibTableColumn
celNeededLicenses = _CelNeededLicenses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 6),
    _CelNeededLicenses_Type()
)
celNeededLicenses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celNeededLicenses.setStatus("current")
if mibBuilder.loadTexts:
    celNeededLicenses.setDescription("Number of licenses of type celInUseLicenseType required by this entity (physical or otherwise) at this time to perform the desired services. When this number is more than celInUseLicenses, a shortfall of licenses is indicated. In this case, the object celOperationExpiryTmStamp specifies until how long such condition can continue. ")
_CelOperationExpiryTmStamp_Type = DateAndTime
_CelOperationExpiryTmStamp_Object = MibTableColumn
celOperationExpiryTmStamp = _CelOperationExpiryTmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 4, 1, 7),
    _CelOperationExpiryTmStamp_Type()
)
celOperationExpiryTmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celOperationExpiryTmStamp.setStatus("current")
if mibBuilder.loadTexts:
    celOperationExpiryTmStamp.setDescription("The use of this object is implementation specific. This time-stamp indicates that the physical entity's operation will not continue beyond this time, since for this particular entity (physical or otherwise), celNeededLicenses exceeds celInUseLicenses. Under these conditions, user is expected to install sufficient number of licenses, before this time-stamp expires, to avoid interruption of the operation. No expiration is indicated by a value: Jan 1, 0000. ")
_CelPhysicallyProgLicenseTable_Object = MibTable
celPhysicallyProgLicenseTable = _CelPhysicallyProgLicenseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5)
)
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseTable.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseTable.setDescription("This table contains entries for those physical entities into which licenses have been physically programmed. Depending upon the implementation, this may involve programming the licenses into the non-volatile ram (NVRAM) of a physical entity, such as a service module. An entry in this table is automatically created for those entities which contain such licenses. This table exists independently of all previous tables described in this MIB. The following example illustrates the use of this table for a specific implementation: For a module, if the object celPhysicallyProgLicenseStatus has the value 'hasInstallableLic', it means that this module has never had its programmed licenses installed (or transferred) into any chassis, and therefore its license can be installed (or transferred) if needed. If installation (or transferring) of licenses (programmed on the entity) takes place, it results in incrementing the number of licenses in the license pool (object celPoolLicensesInstalled) for the vendor-specific hardware type corresponding to this module. Once the licenses from the module have been installed (or transferred) into the chassis, the value of the object celPhysicallyProgLicenseStatus changes to 'alreadyInstalled'. This prevents any re-installation or re-use of licenses. This example shows the usage of the module as a vehicle for installing (or transporting) licenses into the license pool. ")
_CelPhysicallyProgLicenseEntry_Object = MibTableRow
celPhysicallyProgLicenseEntry = _CelPhysicallyProgLicenseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1)
)
celPhysicallyProgLicenseEntry.setIndexNames(
    (0, "CISCO-LICENSE-MIB", "celPhysicallyProgSlotNumber"),
    (0, "CISCO-LICENSE-MIB", "celPhysicallyProgLicenseType"),
)
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseEntry.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseEntry.setDescription("Entry containing details on a physically programmed license. ")


class _CelPhysicallyProgSlotNumber_Type(Integer32):
    """Custom type celPhysicallyProgSlotNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CelPhysicallyProgSlotNumber_Type.__name__ = "Integer32"
_CelPhysicallyProgSlotNumber_Object = MibTableColumn
celPhysicallyProgSlotNumber = _CelPhysicallyProgSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 1),
    _CelPhysicallyProgSlotNumber_Type()
)
celPhysicallyProgSlotNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celPhysicallyProgSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgSlotNumber.setDescription("A unique running value used as index into the table. When not 0, this index is interpreted as the slot number (within the chassis) containing the entity that is using licenses. If corresponding entPhysicalIndex (RFC 2737) exists for this slot, celPhysicallyProgEntIndex contains its value. When referring to a physical entity for which a slot is non meaningful, but entPhysicalIndex exists, this index has a value 0 and the object celPhysicallyProgEntIndex contains the corresponding value of entPhysicalIndex. ")
_CelPhysicallyProgLicenseType_Type = LicenseType
_CelPhysicallyProgLicenseType_Object = MibTableColumn
celPhysicallyProgLicenseType = _CelPhysicallyProgLicenseType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 2),
    _CelPhysicallyProgLicenseType_Type()
)
celPhysicallyProgLicenseType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseType.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseType.setDescription("This represents a programmed license type on this entity. ")
_CelPhysicallyProgEntIndex_Type = EntPhysicalIndexOrZero
_CelPhysicallyProgEntIndex_Object = MibTableColumn
celPhysicallyProgEntIndex = _CelPhysicallyProgEntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 3),
    _CelPhysicallyProgEntIndex_Type()
)
celPhysicallyProgEntIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgEntIndex.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgEntIndex.setDescription("When its value is not 0, it represents entPhysicalIndex corresponding to slot for this entry. If entPhysicalIndex is not available, this object is set to 0. ")


class _CelPhysicallyProgLicTypeDescr_Type(SnmpAdminString):
    """Custom type celPhysicallyProgLicTypeDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelPhysicallyProgLicTypeDescr_Type.__name__ = "SnmpAdminString"
_CelPhysicallyProgLicTypeDescr_Object = MibTableColumn
celPhysicallyProgLicTypeDescr = _CelPhysicallyProgLicTypeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 4),
    _CelPhysicallyProgLicTypeDescr_Type()
)
celPhysicallyProgLicTypeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicTypeDescr.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicTypeDescr.setDescription("A textual representation of the licensable feature. Value contained in this object is optional, and if not used, it should be zero length string. ")


class _CelPhysicallyProgLicenses_Type(Unsigned32):
    """Custom type celPhysicallyProgLicenses based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CelPhysicallyProgLicenses_Type.__name__ = "Unsigned32"
_CelPhysicallyProgLicenses_Object = MibTableColumn
celPhysicallyProgLicenses = _CelPhysicallyProgLicenses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 5),
    _CelPhysicallyProgLicenses_Type()
)
celPhysicallyProgLicenses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenses.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenses.setDescription("Number of licenses of type celPhysicallyProgLicenseType programmed into this physical entity. ")


class _CelPhysicallyProgLicenseStatus_Type(Integer32):
    """Custom type celPhysicallyProgLicenseStatus based on Integer32"""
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
        *(("unknown", 1),
          ("noInstallableLic", 2),
          ("hasInstallableLic", 3),
          ("alreadyInstalled", 4))
    )


_CelPhysicallyProgLicenseStatus_Type.__name__ = "Integer32"
_CelPhysicallyProgLicenseStatus_Object = MibTableColumn
celPhysicallyProgLicenseStatus = _CelPhysicallyProgLicenseStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 6),
    _CelPhysicallyProgLicenseStatus_Type()
)
celPhysicallyProgLicenseStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseStatus.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicenseStatus.setDescription("Status of the programmed licenses of the type celPhysicallyProgLicenseType. Depending upon the implementation, all of the programmed licenses of different types on the physical entity may be installed (or transferred) into the license pool owned by the agent at the same time. In this case this object will have the same value for different license types(represented by the object celPhysicallyProgLicenseType). These comments also apply to the next two objects. Note that in this context, 'license installation' is akin to 'license transfer' from physical entity to license pool. The possible values are: unknown (1) noInstallableLic(2): Licenses not programmed on this entity. hasInstallableLic(3): The entity has usable licenses, which can be installed. alreadyInstalled(4): The programmed licenses on this entity have been already installed. ")


class _CelPhysicallyProgLicInstSysName_Type(DisplayString):
    """Custom type celPhysicallyProgLicInstSysName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CelPhysicallyProgLicInstSysName_Type.__name__ = "DisplayString"
_CelPhysicallyProgLicInstSysName_Object = MibTableColumn
celPhysicallyProgLicInstSysName = _CelPhysicallyProgLicInstSysName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 7),
    _CelPhysicallyProgLicInstSysName_Type()
)
celPhysicallyProgLicInstSysName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicInstSysName.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicInstSysName.setDescription("A textual string containing the name of the system to which this entity's programmed licenses were installed. As an example of use of this object, it may be the sysName of node where the license installation/transfer took place. The usefulness of this object is to track the system where such operation was performed. ")


class _CelPhysicallyProgLicInstSerNum_Type(SnmpAdminString):
    """Custom type celPhysicallyProgLicInstSerNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelPhysicallyProgLicInstSerNum_Type.__name__ = "SnmpAdminString"
_CelPhysicallyProgLicInstSerNum_Object = MibTableColumn
celPhysicallyProgLicInstSerNum = _CelPhysicallyProgLicInstSerNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 8),
    _CelPhysicallyProgLicInstSerNum_Type()
)
celPhysicallyProgLicInstSerNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicInstSerNum.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicInstSerNum.setDescription("A textual string containing the serial number of the system to which this entity's programmed licenses were installed. For example, it may be the serial number of the chassis where installation took place. ")


class _CelPhysicallyProgLicSerialNum_Type(SnmpAdminString):
    """Custom type celPhysicallyProgLicSerialNum based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CelPhysicallyProgLicSerialNum_Type.__name__ = "SnmpAdminString"
_CelPhysicallyProgLicSerialNum_Object = MibTableColumn
celPhysicallyProgLicSerialNum = _CelPhysicallyProgLicSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 9),
    _CelPhysicallyProgLicSerialNum_Type()
)
celPhysicallyProgLicSerialNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicSerialNum.setDescription("A textual representation of the license serial number, if any. Value contained by this object is optional, and if it is not used, it should be zero length string. Depending upon the implementation, the licenses of different types can be programmed into the physical entity in one shot and with same value of this object. ")
_CelPhysicallyProgLicUseTmStamp_Type = DateAndTime
_CelPhysicallyProgLicUseTmStamp_Object = MibTableColumn
celPhysicallyProgLicUseTmStamp = _CelPhysicallyProgLicUseTmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 1, 1, 5, 1, 10),
    _CelPhysicallyProgLicUseTmStamp_Type()
)
celPhysicallyProgLicUseTmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    celPhysicallyProgLicUseTmStamp.setStatus("current")
if mibBuilder.loadTexts:
    celPhysicallyProgLicUseTmStamp.setDescription("This represents the time-stamp when the object celPhysicallyProgLicInstSysName was written after licenses were installed to the corresponding system. ")
_CelMIBConformance_ObjectIdentity = ObjectIdentity
celMIBConformance = _CelMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 2)
)
_CelMIBCompliances_ObjectIdentity = ObjectIdentity
celMIBCompliances = _CelMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 2, 1)
)
_CelMIBGroups_ObjectIdentity = ObjectIdentity
celMIBGroups = _CelMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 2, 2)
)

# Managed Objects groups

celMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 2, 2, 1)
)
celMIBGroup.setObjects(
      *(("CISCO-LICENSE-MIB", "celLicenseEntityVendorType"),
        ("CISCO-LICENSE-MIB", "celLicenseSerialNumber"),
        ("CISCO-LICENSE-MIB", "celLicenseInstallEntitySerNum"),
        ("CISCO-LICENSE-MIB", "celLicenseUpdateTimeStamp"),
        ("CISCO-LICENSE-MIB", "celLicenseConfigHistoryIndex"),
        ("CISCO-LICENSE-MIB", "celLicenseUpdateSequenceNum"),
        ("CISCO-LICENSE-MIB", "celLicenseUpdateMethod"),
        ("CISCO-LICENSE-MIB", "celLicenseConfigCount"),
        ("CISCO-LICENSE-MIB", "celLicenseTypeDescr"),
        ("CISCO-LICENSE-MIB", "celPoolLicenseEntityVendorType"),
        ("CISCO-LICENSE-MIB", "celPoolLicenseType"),
        ("CISCO-LICENSE-MIB", "celPoolLicensesInstalled"),
        ("CISCO-LICENSE-MIB", "celPoolLicensesInUse"),
        ("CISCO-LICENSE-MIB", "celPoolLicenseMaxUsage"),
        ("CISCO-LICENSE-MIB", "celInUseLicenseDescr"),
        ("CISCO-LICENSE-MIB", "celInUseLicenses"),
        ("CISCO-LICENSE-MIB", "celEntPhysicalIndex"),
        ("CISCO-LICENSE-MIB", "celNeededLicenses"),
        ("CISCO-LICENSE-MIB", "celOperationExpiryTmStamp"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicenses"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgEntIndex"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicTypeDescr"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicenseStatus"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicInstSysName"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicInstSerNum"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicSerialNum"),
        ("CISCO-LICENSE-MIB", "celPhysicallyProgLicUseTmStamp"))
)
if mibBuilder.loadTexts:
    celMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    celMIBGroup.setDescription("Group containing objects representing the system license details. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

celMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 359, 2, 1, 1)
)
celMIBCompliance.setObjects(
    ("CISCO-LICENSE-MIB", "celMIBGroup")
)
if mibBuilder.loadTexts:
    celMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    celMIBCompliance.setDescription("The Compliance statement for entity license management group. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LICENSE-MIB",
    **{"LicenseType": LicenseType,
       "ciscoLicenseMIB": ciscoLicenseMIB,
       "celMIBNotifications": celMIBNotifications,
       "celMIBObjects": celMIBObjects,
       "celGeneral": celGeneral,
       "celLicenseConfigHistoryTable": celLicenseConfigHistoryTable,
       "celLicenseConfigHistoryEntry": celLicenseConfigHistoryEntry,
       "celLicenseConfigIndex": celLicenseConfigIndex,
       "celLicenseEntityVendorType": celLicenseEntityVendorType,
       "celLicenseSerialNumber": celLicenseSerialNumber,
       "celLicenseInstallEntitySerNum": celLicenseInstallEntitySerNum,
       "celLicenseUpdateTimeStamp": celLicenseUpdateTimeStamp,
       "celLicenseConfigHistoryIndex": celLicenseConfigHistoryIndex,
       "celLicenseUpdateSequenceNum": celLicenseUpdateSequenceNum,
       "celLicenseUpdateMethod": celLicenseUpdateMethod,
       "celLicenseConfigDetailTable": celLicenseConfigDetailTable,
       "celLicenseConfigDetailEntry": celLicenseConfigDetailEntry,
       "celLicenseConfigType": celLicenseConfigType,
       "celLicenseTypeDescr": celLicenseTypeDescr,
       "celLicenseConfigCount": celLicenseConfigCount,
       "celPoolLicenseTable": celPoolLicenseTable,
       "celPoolLicenseEntry": celPoolLicenseEntry,
       "celPoolLicenseIndex": celPoolLicenseIndex,
       "celPoolLicenseEntityVendorType": celPoolLicenseEntityVendorType,
       "celPoolLicenseType": celPoolLicenseType,
       "celPoolLicensesInstalled": celPoolLicensesInstalled,
       "celPoolLicensesInUse": celPoolLicensesInUse,
       "celPoolLicenseMaxUsage": celPoolLicenseMaxUsage,
       "celInUseLicenseTable": celInUseLicenseTable,
       "celInUseLicenseEntry": celInUseLicenseEntry,
       "celInUseSlotIndex": celInUseSlotIndex,
       "celInUseLicenseType": celInUseLicenseType,
       "celEntPhysicalIndex": celEntPhysicalIndex,
       "celInUseLicenseDescr": celInUseLicenseDescr,
       "celInUseLicenses": celInUseLicenses,
       "celNeededLicenses": celNeededLicenses,
       "celOperationExpiryTmStamp": celOperationExpiryTmStamp,
       "celPhysicallyProgLicenseTable": celPhysicallyProgLicenseTable,
       "celPhysicallyProgLicenseEntry": celPhysicallyProgLicenseEntry,
       "celPhysicallyProgSlotNumber": celPhysicallyProgSlotNumber,
       "celPhysicallyProgLicenseType": celPhysicallyProgLicenseType,
       "celPhysicallyProgEntIndex": celPhysicallyProgEntIndex,
       "celPhysicallyProgLicTypeDescr": celPhysicallyProgLicTypeDescr,
       "celPhysicallyProgLicenses": celPhysicallyProgLicenses,
       "celPhysicallyProgLicenseStatus": celPhysicallyProgLicenseStatus,
       "celPhysicallyProgLicInstSysName": celPhysicallyProgLicInstSysName,
       "celPhysicallyProgLicInstSerNum": celPhysicallyProgLicInstSerNum,
       "celPhysicallyProgLicSerialNum": celPhysicallyProgLicSerialNum,
       "celPhysicallyProgLicUseTmStamp": celPhysicallyProgLicUseTmStamp,
       "celMIBConformance": celMIBConformance,
       "celMIBCompliances": celMIBCompliances,
       "celMIBCompliance": celMIBCompliance,
       "celMIBGroups": celMIBGroups,
       "celMIBGroup": celMIBGroup}
)
