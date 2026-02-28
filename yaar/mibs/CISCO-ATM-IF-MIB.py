# SNMP MIB module (CISCO-ATM-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:09 2026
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

(atmInterfaceConfEntry,) = mibBuilder.importSymbols(
    "ATM-MIB",
    "atmInterfaceConfEntry")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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

ciscoAtmIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14)
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIB.setRevisions(
        ("2002-02-13 00:00",
         "2001-08-08 00:00",
         "2001-05-21 00:00",
         "2000-04-11 00:00",
         "1999-03-11 00:00",
         "1997-11-30 00:00",
         "1997-09-10 00:00",
         "1996-11-01 00:00",
         "1996-10-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIB.setLastUpdated("200202130000Z")
if mibBuilder.loadTexts:
    ciscoAtmIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmIfMIB.setDescription("A MIB module for an ATM interface configuration.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NsapAtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are NSAP (20 octets)."


class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(13, 13),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), network prefix (13 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


class UpcMethod(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("passing", 1),
          ("tagging", 2),
          ("dropping", 3))
    )

    if mibBuilder.loadTexts:
        description = "A textual convention defining options for Usage Parameter Control: passing : take no action on cells considered to violate the traffic contract. tagging : set the CLP bit in the header of cells considered to violate the traffic contract. dropping: discard cells considered to violate the traffic contract."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmIfMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoAtmIfMIBNotifications = _CiscoAtmIfMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 0)
)
_CiscoAtmIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmIfMIBObjects = _CiscoAtmIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1)
)
_CiscoAtmIfTable_Object = MibTable
ciscoAtmIfTable = _CiscoAtmIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfTable.setDescription("This table contains ATM local interface configuration parameters, one entry per ATM interface port.")
_CiscoAtmIfEntry_Object = MibTableRow
ciscoAtmIfEntry = _CiscoAtmIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfEntry.setDescription(" This list conatins additonal ATM interface configuration parameters and state variables.")


class _CiscoAtmIfType_Type(Integer32):
    """Custom type ciscoAtmIfType based on Integer32"""
    defaultValue = 2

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
        *(("other", 1),
          ("uni", 2),
          ("pnni", 3),
          ("iisp", 4),
          ("nniPvcOnly", 5),
          ("aini", 6))
    )


_CiscoAtmIfType_Type.__name__ = "Integer32"
_CiscoAtmIfType_Object = MibTableColumn
ciscoAtmIfType = _CiscoAtmIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 1),
    _CiscoAtmIfType_Type()
)
ciscoAtmIfType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfType.setDescription("The type of ATM interface which is either a UNI (User to Network), PNNI, IISP or NNI PVC only. To modify the ciscoAtmIftype, ifAdminStatus has to be down and atmIfIlmiAutoConfiguration disabled.")


class _CiscoAtmIfSide_Type(Integer32):
    """Custom type ciscoAtmIfSide based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("user", 1),
          ("network", 2),
          ("notApplicable", 3))
    )


_CiscoAtmIfSide_Type.__name__ = "Integer32"
_CiscoAtmIfSide_Object = MibTableColumn
ciscoAtmIfSide = _CiscoAtmIfSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 2),
    _CiscoAtmIfSide_Type()
)
ciscoAtmIfSide.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSide.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSide.setDescription("The side of ATM interface which is either a user or network side.NotApplicable value implies that ciscoAtmIftype is other than uni or iisp.")


class _CiscoAtmIfUniType_Type(Integer32):
    """Custom type ciscoAtmIfUniType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("public", 1),
          ("private", 2))
    )


_CiscoAtmIfUniType_Type.__name__ = "Integer32"
_CiscoAtmIfUniType_Object = MibTableColumn
ciscoAtmIfUniType = _CiscoAtmIfUniType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 3),
    _CiscoAtmIfUniType_Type()
)
ciscoAtmIfUniType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfUniType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfUniType.setDescription("The type of User to Network interface is either private or public. If ciscoAtmIfType is not uni then ciscoAtmIfUniType value should be ignored.")


class _CiscoAtmIfPVPs_Type(Integer32):
    """Custom type ciscoAtmIfPVPs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoAtmIfPVPs_Type.__name__ = "Integer32"
_CiscoAtmIfPVPs_Object = MibTableColumn
ciscoAtmIfPVPs = _CiscoAtmIfPVPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 4),
    _CiscoAtmIfPVPs_Type()
)
ciscoAtmIfPVPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfPVPs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfPVPs.setDescription("The number of permanent virtual paths at this interface.")


class _CiscoAtmIfPVCs_Type(Integer32):
    """Custom type ciscoAtmIfPVCs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiscoAtmIfPVCs_Type.__name__ = "Integer32"
_CiscoAtmIfPVCs_Object = MibTableColumn
ciscoAtmIfPVCs = _CiscoAtmIfPVCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 5),
    _CiscoAtmIfPVCs_Type()
)
ciscoAtmIfPVCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfPVCs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfPVCs.setDescription("The number of permanent virtual channels at this interface.")
_CiscoAtmIfActiveSVPs_Type = Gauge32
_CiscoAtmIfActiveSVPs_Object = MibTableColumn
ciscoAtmIfActiveSVPs = _CiscoAtmIfActiveSVPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 6),
    _CiscoAtmIfActiveSVPs_Type()
)
ciscoAtmIfActiveSVPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfActiveSVPs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfActiveSVPs.setDescription("The number of active switched virtual paths at this interface.")
_CiscoAtmIfActiveSVCs_Type = Gauge32
_CiscoAtmIfActiveSVCs_Object = MibTableColumn
ciscoAtmIfActiveSVCs = _CiscoAtmIfActiveSVCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 7),
    _CiscoAtmIfActiveSVCs_Type()
)
ciscoAtmIfActiveSVCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfActiveSVCs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfActiveSVCs.setDescription("The number of active switched virtual channels at this interface.")
_CiscoAtmIfTotalConnections_Type = Gauge32
_CiscoAtmIfTotalConnections_Object = MibTableColumn
ciscoAtmIfTotalConnections = _CiscoAtmIfTotalConnections_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 8),
    _CiscoAtmIfTotalConnections_Type()
)
ciscoAtmIfTotalConnections.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfTotalConnections.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfTotalConnections.setDescription("The total number of existing connections at this interface.")


class _CiscoAtmIfConfVplIf_Type(Integer32):
    """Custom type ciscoAtmIfConfVplIf based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiscoAtmIfConfVplIf_Type.__name__ = "Integer32"
_CiscoAtmIfConfVplIf_Object = MibTableColumn
ciscoAtmIfConfVplIf = _CiscoAtmIfConfVplIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 9),
    _CiscoAtmIfConfVplIf_Type()
)
ciscoAtmIfConfVplIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfConfVplIf.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfConfVplIf.setDescription("The number of configured VP interfaces at this physical interface.")


class _CiscoAtmIfPortType_Type(Integer32):
    """Custom type ciscoAtmIfPortType based on Integer32"""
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
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("cpu", 2),
          ("ethernet", 3),
          ("oc3Utp", 4),
          ("oc3SingleModeFiber", 5),
          ("oc3MultiModeFiber", 6),
          ("oc12SingleModeFiber", 7),
          ("ds3", 8),
          ("e3", 9),
          ("ds1", 10),
          ("e1", 11),
          ("oc3Utp3", 12),
          ("oc3Utp5", 13),
          ("oc3SmIr", 14),
          ("oc3SmIrPlus", 15),
          ("oc3SmLr", 16),
          ("oc3Pof", 17),
          ("oc12MultiModeFiber", 18),
          ("oc12SmIr", 19),
          ("oc12SmIrPlus", 20),
          ("oc12SmLr", 21),
          ("oc12Pof", 22),
          ("oc12SmLr2", 23),
          ("oc12SmLr3", 24),
          ("atm25", 25))
    )


_CiscoAtmIfPortType_Type.__name__ = "Integer32"
_CiscoAtmIfPortType_Object = MibTableColumn
ciscoAtmIfPortType = _CiscoAtmIfPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 10),
    _CiscoAtmIfPortType_Type()
)
ciscoAtmIfPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfPortType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfPortType.setDescription("The type of physical layer medium on the port.")


class _CiscoAtmIfXmitLed_Type(Integer32):
    """Custom type ciscoAtmIfXmitLed based on Integer32"""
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
        *(("off", 1),
          ("steadyGreen", 2),
          ("steadyYellow", 3),
          ("steadyRed", 4),
          ("flashGreen", 5),
          ("flashYellow", 6),
          ("flashRed", 7))
    )


_CiscoAtmIfXmitLed_Type.__name__ = "Integer32"
_CiscoAtmIfXmitLed_Object = MibTableColumn
ciscoAtmIfXmitLed = _CiscoAtmIfXmitLed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 11),
    _CiscoAtmIfXmitLed_Type()
)
ciscoAtmIfXmitLed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfXmitLed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfXmitLed.setDescription("The transmit LED color of this port.")


class _CiscoAtmIfRecvLed_Type(Integer32):
    """Custom type ciscoAtmIfRecvLed based on Integer32"""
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
        *(("off", 1),
          ("steadyGreen", 2),
          ("steadyYellow", 3),
          ("steadyRed", 4),
          ("flashGreen", 5),
          ("flashYellow", 6),
          ("flashRed", 7))
    )


_CiscoAtmIfRecvLed_Type.__name__ = "Integer32"
_CiscoAtmIfRecvLed_Object = MibTableColumn
ciscoAtmIfRecvLed = _CiscoAtmIfRecvLed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 12),
    _CiscoAtmIfRecvLed_Type()
)
ciscoAtmIfRecvLed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfRecvLed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfRecvLed.setDescription("The receive LED color of this port.")
_CiscoAtmIfXmitCells_Type = Counter32
_CiscoAtmIfXmitCells_Object = MibTableColumn
ciscoAtmIfXmitCells = _CiscoAtmIfXmitCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 13),
    _CiscoAtmIfXmitCells_Type()
)
ciscoAtmIfXmitCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfXmitCells.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfXmitCells.setDescription("The number of cells transmitted of this interface, including p2p and p2mp cells.")
_CiscoAtmIfRecvCells_Type = Counter32
_CiscoAtmIfRecvCells_Object = MibTableColumn
ciscoAtmIfRecvCells = _CiscoAtmIfRecvCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 14),
    _CiscoAtmIfRecvCells_Type()
)
ciscoAtmIfRecvCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfRecvCells.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfRecvCells.setDescription("The number of cells received of this interface, including p2p and p2mp cells.")


class _CiscoAtmIfSvcMinVci_Type(Integer32):
    """Custom type ciscoAtmIfSvcMinVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoAtmIfSvcMinVci_Type.__name__ = "Integer32"
_CiscoAtmIfSvcMinVci_Object = MibTableColumn
ciscoAtmIfSvcMinVci = _CiscoAtmIfSvcMinVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 15),
    _CiscoAtmIfSvcMinVci_Type()
)
ciscoAtmIfSvcMinVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcMinVci.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcMinVci.setDescription("The minimum of the range of values from which VCI's are assigned to new SVC connections. By this value being larger, more VCI's are reserved for setting up PVCs. This applies to every VPI of the physical interface and every logical port. The object is deprecated because it is recommended to use ciscoAtmInterfaceConfMinSvccVci of the CISCO-ATM2-MIB which is meant for the same purpose.")


class _CiscoAtmIfIlmiConfiguration_Type(Integer32):
    """Custom type ciscoAtmIfIlmiConfiguration based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoAtmIfIlmiConfiguration_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiConfiguration_Object = MibTableColumn
ciscoAtmIfIlmiConfiguration = _CiscoAtmIfIlmiConfiguration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 16),
    _CiscoAtmIfIlmiConfiguration_Type()
)
ciscoAtmIfIlmiConfiguration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiConfiguration.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiConfiguration.setDescription("Enable/Disable ILMI configuration on this interface. The configuration takes effect only on the next interface restart. Disabling this object will also disable atmIfIlmiAddressRegistration and atmIfIlmiAutoConfiguration and atmIfIlmiKeepAlive")


class _CiscoAtmIfIlmiAddressRegistration_Type(Integer32):
    """Custom type ciscoAtmIfIlmiAddressRegistration based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoAtmIfIlmiAddressRegistration_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiAddressRegistration_Object = MibTableColumn
ciscoAtmIfIlmiAddressRegistration = _CiscoAtmIfIlmiAddressRegistration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 17),
    _CiscoAtmIfIlmiAddressRegistration_Type()
)
ciscoAtmIfIlmiAddressRegistration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAddressRegistration.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAddressRegistration.setDescription("Enable/Disable ILMI Address Registration on on this interface. The configuration takes effect only on the next interface restart.")


class _CiscoAtmIfIlmiAutoConfiguration_Type(Integer32):
    """Custom type ciscoAtmIfIlmiAutoConfiguration based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoAtmIfIlmiAutoConfiguration_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiAutoConfiguration_Object = MibTableColumn
ciscoAtmIfIlmiAutoConfiguration = _CiscoAtmIfIlmiAutoConfiguration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 18),
    _CiscoAtmIfIlmiAutoConfiguration_Type()
)
ciscoAtmIfIlmiAutoConfiguration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAutoConfiguration.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAutoConfiguration.setDescription("Enable/Disable ILMI link and interface type determination. The configuration takes effect only on the next interface restart.")


class _CiscoAtmIfIlmiKeepAlive_Type(Integer32):
    """Custom type ciscoAtmIfIlmiKeepAlive based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiscoAtmIfIlmiKeepAlive_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiKeepAlive_Object = MibTableColumn
ciscoAtmIfIlmiKeepAlive = _CiscoAtmIfIlmiKeepAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 19),
    _CiscoAtmIfIlmiKeepAlive_Type()
)
ciscoAtmIfIlmiKeepAlive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiKeepAlive.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiKeepAlive.setUnits("seconds")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiKeepAlive.setDescription("The amount of time that should elapse between successive ILMI keepalive messages sent on this interface. A value of 0 disables ILMI keepalive messages on this interface.")
_CiscoAtmIfSoftVcDestAddress_Type = NsapAtmAddr
_CiscoAtmIfSoftVcDestAddress_Object = MibTableColumn
ciscoAtmIfSoftVcDestAddress = _CiscoAtmIfSoftVcDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 20),
    _CiscoAtmIfSoftVcDestAddress_Type()
)
ciscoAtmIfSoftVcDestAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfSoftVcDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSoftVcDestAddress.setDescription("The 20 byte ATM address of the destination ATM interface for soft ATM PVC/PVP")


class _CiscoAtmIfUniSignallingVersion_Type(Integer32):
    """Custom type ciscoAtmIfUniSignallingVersion based on Integer32"""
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
        *(("notApplicable", 1),
          ("atmfUni3Dot0", 2),
          ("atmfUni3Dot1", 3),
          ("atmfUni4Dot0", 4))
    )


_CiscoAtmIfUniSignallingVersion_Type.__name__ = "Integer32"
_CiscoAtmIfUniSignallingVersion_Object = MibTableColumn
ciscoAtmIfUniSignallingVersion = _CiscoAtmIfUniSignallingVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 21),
    _CiscoAtmIfUniSignallingVersion_Type()
)
ciscoAtmIfUniSignallingVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfUniSignallingVersion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfUniSignallingVersion.setDescription("The version of UNI signalling that is currently being used on the interface. The appropriate value, either atmfUni3Dot0, atmfUni3Dot1 or atmfUni4Dot0, is used when the interface is an UNI or IISP interface. The value notApplicable is used when the interface is a PNNI interface or when signalling is disabled. This may reflect a manually configured value for the signalling version, or may be determined by other means such as auto-configuration.Setting this variable to a value of 'notApplicable' is not allowed. To modify the ciscoAtmIfUniSignallingVersion, ifAdminStatus has to be down and atmIfIlmiAutoConfiguration disabled.")


class _CiscoAtmIfSvcUpcIntent_Type(Integer32):
    """Custom type ciscoAtmIfSvcUpcIntent based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("passing", 1),
          ("tagging", 2),
          ("dropping", 3))
    )


_CiscoAtmIfSvcUpcIntent_Type.__name__ = "Integer32"
_CiscoAtmIfSvcUpcIntent_Object = MibTableColumn
ciscoAtmIfSvcUpcIntent = _CiscoAtmIfSvcUpcIntent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 22),
    _CiscoAtmIfSvcUpcIntent_Type()
)
ciscoAtmIfSvcUpcIntent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntent.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntent.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs. This object has been deprecated in favor of the per-service category objects ciscoAtmIfSvcUpcIntentCbr, ciscoAtmIfSvcUpcIntentVbrRt, ciscoAtmIfSvcUpcIntentVbrNrt, ciscoAtmIfSvcUpcIntentAbr, ciscoAtmIfSvcUpcIntentUbr. Note that if those objects are set to different values, the return value for this object cannot be correct.")


class _CiscoAtmIfAddressType_Type(Integer32):
    """Custom type ciscoAtmIfAddressType based on Integer32"""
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
        *(("nsap", 1),
          ("esi", 2),
          ("e164", 3),
          ("null", 4))
    )


_CiscoAtmIfAddressType_Type.__name__ = "Integer32"
_CiscoAtmIfAddressType_Object = MibTableColumn
ciscoAtmIfAddressType = _CiscoAtmIfAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 23),
    _CiscoAtmIfAddressType_Type()
)
ciscoAtmIfAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfAddressType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoAtmIfAddressType.setDescription("An indication of the type of the ATM addresses on this interface. To configure a new atm address, set ciscoAtmIfAddress to the address, then set this object to ether nsap(1), or esi(2), or e164(3), depending on the type of address of ciscoAtmIfAddress. To delete the address, set this object to null(4). Adding nsap address type to this interface has the effect of canceling the existing esi address, if there is one. Similarly, adding the esi address on this interface also has the effect of removing the existing nsap address. The value of ciscoAtmIfAddress has no effect when this object is set to null(4). For the switch, the nsap/esi address can only exist on the cpu port for signalling applications.")


class _CiscoAtmIfAddress_Type(OctetString):
    """Custom type ciscoAtmIfAddress based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(6, 6),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(20, 20),
    )


_CiscoAtmIfAddress_Type.__name__ = "OctetString"
_CiscoAtmIfAddress_Object = MibTableColumn
ciscoAtmIfAddress = _CiscoAtmIfAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 24),
    _CiscoAtmIfAddress_Type()
)
ciscoAtmIfAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfAddress.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoAtmIfAddress.setDescription("The ATM address of this interface, which can be either nsap, esi or e164. For the switch, the nsap/esi address can only exist on the cpu port.")


class _CiscoAtmIfWellKnownVcMode_Type(Integer32):
    """Custom type ciscoAtmIfWellKnownVcMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("automatic", 1),
          ("manual", 2),
          ("manualDeleteUponEntry", 3))
    )


_CiscoAtmIfWellKnownVcMode_Type.__name__ = "Integer32"
_CiscoAtmIfWellKnownVcMode_Object = MibTableColumn
ciscoAtmIfWellKnownVcMode = _CiscoAtmIfWellKnownVcMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 31),
    _CiscoAtmIfWellKnownVcMode_Type()
)
ciscoAtmIfWellKnownVcMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfWellKnownVcMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfWellKnownVcMode.setDescription("Indicates whether well-known VCs should be automatically or manually created for the interface. In automatic(1) mode, well-known VCs will be created with default VPI/VCI values upon startup or upon entry to the automatic mode. While in this mode, well-known VCs will not be allowed to be deleted or modified by user commands. This is the default mode at startup for equipment which supports automatic well-known VC creation. In manual(2) mode, well-known VCs won't be automatically created. Instead, the user will be allowed to delete and create PVCs with the reserved encapsulation types aalQsAal, aal5Ilmi, and aal5Pnni as applicable. And these PVCs will be allowed to have VCI values in the range <5-16383>, instead of <32-16383>. The manualDeleteUponEntry(3) action causes any existing VCs with reserved encapsulation types (aalQsAal, aal5Ilmi or aal5Pnni) to be deleted for this interface as it enters the manual state.")


class _CiscoAtmIfSignallingAdminStatus_Type(Integer32):
    """Custom type ciscoAtmIfSignallingAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoAtmIfSignallingAdminStatus_Type.__name__ = "Integer32"
_CiscoAtmIfSignallingAdminStatus_Object = MibTableColumn
ciscoAtmIfSignallingAdminStatus = _CiscoAtmIfSignallingAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 32),
    _CiscoAtmIfSignallingAdminStatus_Type()
)
ciscoAtmIfSignallingAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSignallingAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSignallingAdminStatus.setDescription("Enable/Disable signalling/sscop on this interface.The disabled(2) action causes all the active SVCs on this interface to be cleared.")


class _CiscoAtmIfCdLed_Type(Integer32):
    """Custom type ciscoAtmIfCdLed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("off", 1),
          ("steadyGreen", 2))
    )


_CiscoAtmIfCdLed_Type.__name__ = "Integer32"
_CiscoAtmIfCdLed_Object = MibTableColumn
ciscoAtmIfCdLed = _CiscoAtmIfCdLed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 33),
    _CiscoAtmIfCdLed_Type()
)
ciscoAtmIfCdLed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfCdLed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfCdLed.setDescription("The Cd LED color of this port.")


class _CiscoAtmIfIlmiAccessFilter_Type(Integer32):
    """Custom type ciscoAtmIfIlmiAccessFilter based on Integer32"""
    defaultValue = 5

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
        *(("permitAll", 1),
          ("permitPrefix", 2),
          ("permitPrefixAndWellknownGroups", 3),
          ("permitPrefixAndAllGroups", 4),
          ("useGlobalDefaultFilter", 5))
    )


_CiscoAtmIfIlmiAccessFilter_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiAccessFilter_Object = MibTableColumn
ciscoAtmIfIlmiAccessFilter = _CiscoAtmIfIlmiAccessFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 34),
    _CiscoAtmIfIlmiAccessFilter_Type()
)
ciscoAtmIfIlmiAccessFilter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAccessFilter.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAccessFilter.setDescription("The access filter which allows or denies certain ILMI registered addresses on this interface when ciscoAtmIfIlmiAddressRegistration is set to enable(1). permitAll - This permits all ILMI registered addresses. permitPrefix - The address being registered by ILMI should have their prefix portion of the address match the ILMI prefixes used on this interface. If there are any per-interface ILMI address prefixes configured, then the prefixes derived from the switch addresses are not considered ILMI prefixes for this interface. permitPrefixAndWellknownGroups - This is same as 'permitPrefix' but in addition it also allows the well-known group addresses. The well-known group addresses will be the old LECS address and any address matching the ATM Forum address prefix for well known addresses. (i.e.,C5.0079.0000.0000.0000.0000.0000.00A03E) permitPrefixAndAllGroups - This is same as 'permitPrefix' but in addition it allows all group addresses. useGlobalDefaultFilter - It indicates that this interface uses the per-switch global default filter")


class _CiscoAtmIfConfigAESA_Type(OctetString):
    """Custom type ciscoAtmIfConfigAESA based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(7, 7),
        ValueSizeConstraint(20, 20),
    )


_CiscoAtmIfConfigAESA_Type.__name__ = "OctetString"
_CiscoAtmIfConfigAESA_Object = MibTableColumn
ciscoAtmIfConfigAESA = _CiscoAtmIfConfigAESA_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 35),
    _CiscoAtmIfConfigAESA_Type()
)
ciscoAtmIfConfigAESA.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfConfigAESA.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfConfigAESA.setDescription("The ATM End System Address (AESA) of this interface can be configured by entering the full 20 octet AESA, or the 6 octet ESI and 1 octet Selector Byte. If the ESI and Selector Byte are entered, the full AESA will be formed using a 13 octet prefix from ILMI. The full AESA can be read using ciscoAtmIfDerivedAESA. A length of zero indicates that no AESA is configured. For the switch, the AESA address can only exist on the cpu port.")
_CiscoAtmIfDerivedAESA_Type = AtmAddr
_CiscoAtmIfDerivedAESA_Object = MibTableColumn
ciscoAtmIfDerivedAESA = _CiscoAtmIfDerivedAESA_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 36),
    _CiscoAtmIfDerivedAESA_Type()
)
ciscoAtmIfDerivedAESA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfDerivedAESA.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfDerivedAESA.setDescription("The ATM End System Address (AESA) of this interface. The AESA is configured using ciscoAtmIfConfigAESA or can be automatically generated. A length of zero indicates that no AESA is specified. For the switch, the AESA address can only exist on the cpu port.")
_CiscoAtmIfE164Address_Type = AtmAddr
_CiscoAtmIfE164Address_Object = MibTableColumn
ciscoAtmIfE164Address = _CiscoAtmIfE164Address_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 37),
    _CiscoAtmIfE164Address_Type()
)
ciscoAtmIfE164Address.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfE164Address.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfE164Address.setDescription("The ATM E164 address of this interface. When a native E.164 number is configured for this inteface, only native E.164 numbers are transmitted/received as the called/calling party numbers. The presence of an ATM E164 address allows both an algorithmic translation between the native E164 number and E164 AESA address formats (see ciscoAtmIfE164AutoConversionOnly) and use of the ATM E164 Address for the calling/called party number of transmitted/received calls. Entering an address will disable ciscoAtmIfE164AutoConversionOnly. An address of length zero indicates that no address is specified. For the switch, the E164 address cannot exist on the cpu port.")
_CiscoAtmIfE164AutoConversionOnly_Type = TruthValue
_CiscoAtmIfE164AutoConversionOnly_Object = MibTableColumn
ciscoAtmIfE164AutoConversionOnly = _CiscoAtmIfE164AutoConversionOnly_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 38),
    _CiscoAtmIfE164AutoConversionOnly_Type()
)
ciscoAtmIfE164AutoConversionOnly.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfE164AutoConversionOnly.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfE164AutoConversionOnly.setDescription("Enable/Disable E164 auto conversion only on this interface. The E164 auto-conversion allows for algorithmic translation between the native E164 number and E164 AESA address formats. This object is used when there is no native E.164 number specified for this interface (see ciscoAtmIfE164Address), to specify that only native E.164 numbers are transmitted/received as the called/calling party numbers and to enable/disable E164 auto-conversion. For the switch, E164 auto-conversion cannot exist on the cpu port.")
_CiscoAtmIfRxCellUpcViolations_Type = Counter32
_CiscoAtmIfRxCellUpcViolations_Object = MibTableColumn
ciscoAtmIfRxCellUpcViolations = _CiscoAtmIfRxCellUpcViolations_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 39),
    _CiscoAtmIfRxCellUpcViolations_Type()
)
ciscoAtmIfRxCellUpcViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfRxCellUpcViolations.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfRxCellUpcViolations.setDescription("The total number of nonconforming cells detected by Usage Parameter Control (UPC) for cells received on this interface. This object is not instantiated on systems that do not have support for collecting such statistics.")
_CiscoAtmIfRxCellDiscards_Type = Counter32
_CiscoAtmIfRxCellDiscards_Object = MibTableColumn
ciscoAtmIfRxCellDiscards = _CiscoAtmIfRxCellDiscards_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 40),
    _CiscoAtmIfRxCellDiscards_Type()
)
ciscoAtmIfRxCellDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfRxCellDiscards.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfRxCellDiscards.setDescription("The total number of cells that were discarded within the switch. The cells can be discarded due to non conformance detected by Usage Parameter Control (UPC) or queue overflows within the switch. This object is not instantiated on systems that do not have support for collecting such statistics.")


class _CiscoAtmIfIlmiFSMState_Type(Integer32):
    """Custom type ciscoAtmIfIlmiFSMState based on Integer32"""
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
        *(("down", 1),
          ("restarting", 2),
          ("waitDevType", 3),
          ("deviceAndPortTypeComplete", 4),
          ("awaitPnniConfig", 5),
          ("pnniConfigComplete", 6),
          ("awaitRestartAck", 7),
          ("upAndNormal", 8))
    )


_CiscoAtmIfIlmiFSMState_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiFSMState_Object = MibTableColumn
ciscoAtmIfIlmiFSMState = _CiscoAtmIfIlmiFSMState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 41),
    _CiscoAtmIfIlmiFSMState_Type()
)
ciscoAtmIfIlmiFSMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiFSMState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiFSMState.setDescription("The ILMI states meaningful when the value of ciscoAtmIfIlmiConfiguration indicates that the ILMI is enabled for an ATM interface: down -- Stopped or just booted or interface down restarting -- Establishing link connectivity waitDevType -- Awaiting device type from peer deviceAndPortTypeComplete -- Determined device and/or port type awaitPnniConfig -- Awaiting PNNI configuration from peer pnniConfigComplete -- Completed interface PNNI configuration awaitRestartAck -- Awaiting peer range values after restart upAndNormal -- Up and normal.")
_CiscoAtmIfIlmiUpDownChanges_Type = Counter32
_CiscoAtmIfIlmiUpDownChanges_Object = MibTableColumn
ciscoAtmIfIlmiUpDownChanges = _CiscoAtmIfIlmiUpDownChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 42),
    _CiscoAtmIfIlmiUpDownChanges_Type()
)
ciscoAtmIfIlmiUpDownChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiUpDownChanges.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiUpDownChanges.setDescription("The number of times ILMI enters and leaves the state of upAndNormal.")


class _CiscoAtmIfSscopFSMState_Type(Integer32):
    """Custom type ciscoAtmIfSscopFSMState based on Integer32"""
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
        *(("idle", 1),
          ("outgoingConnectionPending", 2),
          ("incomingConnectionPending", 3),
          ("dataTransferReady", 4),
          ("outgoingDisconnectionPending", 5),
          ("outgoingResyncPending", 6),
          ("incomingResyncPending", 7),
          ("outgoingRecoveryPending", 8),
          ("incomingRecoveryPending", 9),
          ("concurrentResyncPending", 10))
    )


_CiscoAtmIfSscopFSMState_Type.__name__ = "Integer32"
_CiscoAtmIfSscopFSMState_Object = MibTableColumn
ciscoAtmIfSscopFSMState = _CiscoAtmIfSscopFSMState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 43),
    _CiscoAtmIfSscopFSMState_Type()
)
ciscoAtmIfSscopFSMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfSscopFSMState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSscopFSMState.setReference("ITU-T Recommendation Q.2110 (07/94)")
if mibBuilder.loadTexts:
    ciscoAtmIfSscopFSMState.setDescription("The SSCOP state for an ATM interface as defined by the ITU-T. The state is idle when the interface is down or SSCOP is not enabled on the ATM interface")
_CiscoAtmIfSscopUpDownChanges_Type = Counter32
_CiscoAtmIfSscopUpDownChanges_Object = MibTableColumn
ciscoAtmIfSscopUpDownChanges = _CiscoAtmIfSscopUpDownChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 44),
    _CiscoAtmIfSscopUpDownChanges_Type()
)
ciscoAtmIfSscopUpDownChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoAtmIfSscopUpDownChanges.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSscopUpDownChanges.setDescription("The number of times SSCOP enters and leaves the state of DataTransferReady.")


class _CiscoAtmIfSvcUpcIntentCbr_Type(UpcMethod):
    """Custom type ciscoAtmIfSvcUpcIntentCbr based on UpcMethod"""
    defaultValue = 1


_CiscoAtmIfSvcUpcIntentCbr_Type.__name__ = "UpcMethod"
_CiscoAtmIfSvcUpcIntentCbr_Object = MibTableColumn
ciscoAtmIfSvcUpcIntentCbr = _CiscoAtmIfSvcUpcIntentCbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 45),
    _CiscoAtmIfSvcUpcIntentCbr_Type()
)
ciscoAtmIfSvcUpcIntentCbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentCbr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentCbr.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for Constant Bit Rate SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs.")


class _CiscoAtmIfSvcUpcIntentVbrRt_Type(UpcMethod):
    """Custom type ciscoAtmIfSvcUpcIntentVbrRt based on UpcMethod"""
    defaultValue = 1


_CiscoAtmIfSvcUpcIntentVbrRt_Type.__name__ = "UpcMethod"
_CiscoAtmIfSvcUpcIntentVbrRt_Object = MibTableColumn
ciscoAtmIfSvcUpcIntentVbrRt = _CiscoAtmIfSvcUpcIntentVbrRt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 46),
    _CiscoAtmIfSvcUpcIntentVbrRt_Type()
)
ciscoAtmIfSvcUpcIntentVbrRt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentVbrRt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentVbrRt.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for Variable Bit Rate - Real Time SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs.")


class _CiscoAtmIfSvcUpcIntentVbrNrt_Type(UpcMethod):
    """Custom type ciscoAtmIfSvcUpcIntentVbrNrt based on UpcMethod"""
    defaultValue = 1


_CiscoAtmIfSvcUpcIntentVbrNrt_Type.__name__ = "UpcMethod"
_CiscoAtmIfSvcUpcIntentVbrNrt_Object = MibTableColumn
ciscoAtmIfSvcUpcIntentVbrNrt = _CiscoAtmIfSvcUpcIntentVbrNrt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 47),
    _CiscoAtmIfSvcUpcIntentVbrNrt_Type()
)
ciscoAtmIfSvcUpcIntentVbrNrt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentVbrNrt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentVbrNrt.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for Variable Bit Rate - Non Real Time SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs.")


class _CiscoAtmIfSvcUpcIntentAbr_Type(UpcMethod):
    """Custom type ciscoAtmIfSvcUpcIntentAbr based on UpcMethod"""
    defaultValue = 1


_CiscoAtmIfSvcUpcIntentAbr_Type.__name__ = "UpcMethod"
_CiscoAtmIfSvcUpcIntentAbr_Object = MibTableColumn
ciscoAtmIfSvcUpcIntentAbr = _CiscoAtmIfSvcUpcIntentAbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 48),
    _CiscoAtmIfSvcUpcIntentAbr_Type()
)
ciscoAtmIfSvcUpcIntentAbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentAbr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentAbr.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for Available Bit Rate SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs.")


class _CiscoAtmIfSvcUpcIntentUbr_Type(UpcMethod):
    """Custom type ciscoAtmIfSvcUpcIntentUbr based on UpcMethod"""
    defaultValue = 1


_CiscoAtmIfSvcUpcIntentUbr_Type.__name__ = "UpcMethod"
_CiscoAtmIfSvcUpcIntentUbr_Object = MibTableColumn
ciscoAtmIfSvcUpcIntentUbr = _CiscoAtmIfSvcUpcIntentUbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 1, 1, 49),
    _CiscoAtmIfSvcUpcIntentUbr_Type()
)
ciscoAtmIfSvcUpcIntentUbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentUbr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfSvcUpcIntentUbr.setDescription("Determines the policing (Usage Parameter Control or UPC) action to take for Unspecified Bit Rate SVCs established through this interface. Values other than passing are allowed only if policing is supported on the interface. Also serves to determine UPC to use on the terminating (destination) half-leg of Soft PVCs.")


class _CiscoAtmIfIlmiAccessGlobalDefaultFilter_Type(Integer32):
    """Custom type ciscoAtmIfIlmiAccessGlobalDefaultFilter based on Integer32"""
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
        *(("permitAll", 1),
          ("permitPrefix", 2),
          ("permitPrefixAndWellknownGroups", 3),
          ("permitPrefixAndAllGroups", 4))
    )


_CiscoAtmIfIlmiAccessGlobalDefaultFilter_Type.__name__ = "Integer32"
_CiscoAtmIfIlmiAccessGlobalDefaultFilter_Object = MibScalar
ciscoAtmIfIlmiAccessGlobalDefaultFilter = _CiscoAtmIfIlmiAccessGlobalDefaultFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 2),
    _CiscoAtmIfIlmiAccessGlobalDefaultFilter_Type()
)
ciscoAtmIfIlmiAccessGlobalDefaultFilter.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAccessGlobalDefaultFilter.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfIlmiAccessGlobalDefaultFilter.setDescription("The global default access filter which set the per-switch default access filter for ILMI address registration on all interfaces. permitAll - This permits all ILMI registered addresses. permitPrefix - The address being registered by ILMI should have their prefix portion of the address match the ILMI prefixes used on this interface. If there are any per-interface ILMI address prefixes configured, then the prefixes derived from the switch addresses are not considered ILMI prefixes for this interface. permitPrefixAndWellknownGroups - This is same as 'permitPrefix' but in addition it also allows the well-known group addresses. The well-known group addresses will be the old LECS address and any address matching the ATM Forum address prefix for well known addresses. (i.e.,C5.0079.0000.0000.0000.0000.0000.00A03E) permitPrefixAndAllGroups - This is same as 'permitPrefix' but in addition it allows all group addresses.")


class _CiscoAtmIfNotifsEnabled_Type(TruthValue):
    """Custom type ciscoAtmIfNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CiscoAtmIfNotifsEnabled_Type.__name__ = "TruthValue"
_CiscoAtmIfNotifsEnabled_Object = MibScalar
ciscoAtmIfNotifsEnabled = _CiscoAtmIfNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 1, 3),
    _CiscoAtmIfNotifsEnabled_Type()
)
ciscoAtmIfNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfNotifsEnabled.setDescription("Allows enabling/disabling of notifications for ATM Interface events")
_CiscoAtmIfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmIfMIBConformance = _CiscoAtmIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3)
)
_CiscoAtmIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmIfMIBCompliances = _CiscoAtmIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1)
)
_CiscoAtmIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmIfMIBGroups = _CiscoAtmIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2)
)
atmInterfaceConfEntry.registerAugmentions(
    ("CISCO-ATM-IF-MIB",
     "ciscoAtmIfEntry")
)
ciscoAtmIfEntry.setIndexNames(*atmInterfaceConfEntry.getIndexNames())

# Managed Objects groups

ciscoAtmIfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 1)
)
ciscoAtmIfMIBGroup.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSide"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfUniType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPVPs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPVCs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfActiveSVPs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfActiveSVCs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfTotalConnections"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfConfVplIf"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPortType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfXmitLed"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfRecvLed"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfXmitCells"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfRecvCells"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcMinVci"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiConfiguration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAddressRegistration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAutoConfiguration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiKeepAlive"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSoftVcDestAddress"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfCdLed"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup.setDescription("A collection of objects providing the information about ATM interface related information also an ability to configure certain parameters of ATM interface.")

ciscoAtmIfMIBGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 2)
)
ciscoAtmIfMIBGroup2.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfUniSignallingVersion"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntent"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup2.setDescription("Additional collection of objects providing ATM interface related information.")

ciscoAtmIfMIBGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 3)
)
ciscoAtmIfMIBGroup3.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfAddressType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfAddress"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfWellKnownVcMode"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSignallingAdminStatus"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup3.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup3.setDescription("Additional collection of objects providing ATM interface related information.")

ciscoAtmIfMIBGroup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 4)
)
ciscoAtmIfMIBGroup4.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAccessGlobalDefaultFilter"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAccessFilter"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup4.setDescription("Additional collection of objects providing ATM switch and interface related information on Access Filter for ILMI Address Registration.")

ciscoAtmIfMIBGroup5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 5)
)
ciscoAtmIfMIBGroup5.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfConfigAESA"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfDerivedAESA"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfE164Address"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfE164AutoConversionOnly"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup5.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup5.setDescription("Additional collection of objects providing ATM switch and interface related information for ATM Addresses.")

ciscoAtmIfMIBGroup6 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 6)
)
ciscoAtmIfMIBGroup6.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfWellKnownVcMode"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSignallingAdminStatus"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup6.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup6.setDescription("Additional collection of objects providing ATM interface related information.")

ciscoAtmIfMIBGroup7 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 7)
)
ciscoAtmIfMIBGroup7.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfRxCellUpcViolations"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfRxCellDiscards"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiFSMState"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiUpDownChanges"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSscopFSMState"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSscopUpDownChanges"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup7.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup7.setDescription("Additional collection of objects providing ATM switch interface Resource Manager, ILMI and Signalling related information.")

ciscoAtmIfMIBGroup8 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 8)
)
ciscoAtmIfMIBGroup8.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfUniSignallingVersion"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntentCbr"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntentVbrRt"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntentVbrNrt"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntentAbr"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSvcUpcIntentUbr"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup8.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup8.setDescription("Additional collection of objects providing ATM interface related information.")

ciscoAtmIfMIBGroup9 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 9)
)
ciscoAtmIfMIBGroup9.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSide"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfUniType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPVPs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPVCs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfActiveSVPs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfActiveSVCs"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfTotalConnections"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfConfVplIf"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfPortType"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfXmitLed"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfRecvLed"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfXmitCells"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfRecvCells"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiConfiguration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAddressRegistration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiAutoConfiguration"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiKeepAlive"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSoftVcDestAddress"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfCdLed"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup9.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup9.setDescription("A collection of objects providing the information about ATM interface related information also an ability to configure certain parameters of ATM interface.")

ciscoAtmIfMIBGroup10 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 10)
)
ciscoAtmIfMIBGroup10.setObjects(
    ("CISCO-ATM-IF-MIB", "ciscoAtmIfNotifsEnabled")
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup10.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfMIBGroup10.setDescription("Additional objects providing means to enable/disable notifications related to the interface ILMI and SSCOP state")


# Notification objects

ciscoAtmIfEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 0, 1)
)
ciscoAtmIfEvent.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfIlmiFSMState"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfSscopFSMState"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfEvent.setDescription("This notification is generated when ever ILMI or SSCOP FSM state changes")


# Notifications groups

ciscoAtmIfNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 2, 11)
)
ciscoAtmIfNotifyGroup.setObjects(
    ("CISCO-ATM-IF-MIB", "ciscoAtmIfEvent")
)
if mibBuilder.loadTexts:
    ciscoAtmIfNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfNotifyGroup.setDescription("Interface ILMI and SSCOP FSM notifications")


# Agent capabilities


# Module compliance

ciscoAtmIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 1)
)
ciscoAtmIfMIBCompliance.setObjects(
    ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 2)
)
ciscoAtmIfMIBCompliance2.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup2"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance2.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 3)
)
ciscoAtmIfMIBCompliance3.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup2"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup3"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance3.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance3.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 4)
)
ciscoAtmIfMIBCompliance4.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup2"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup3"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup4"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance4.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance4.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 5)
)
ciscoAtmIfMIBCompliance5.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup2"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup3"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup4"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup5"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance5.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance5.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 6)
)
ciscoAtmIfMIBCompliance6.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup2"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup4"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup5"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup6"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup7"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance6.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance6.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 7)
)
ciscoAtmIfMIBCompliance7.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup4"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup5"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup6"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup7"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup8"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance7.setDescription("The compliance statement for the Cisco ATM interface group.")

ciscoAtmIfMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 14, 3, 1, 8)
)
ciscoAtmIfMIBCompliance8.setObjects(
      *(("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup4"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup5"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup6"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup7"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup8"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup9"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfMIBGroup10"),
        ("CISCO-ATM-IF-MIB", "ciscoAtmIfNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfMIBCompliance8.setDescription("The compliance statement for the Cisco ATM interface group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-IF-MIB",
    **{"NsapAtmAddr": NsapAtmAddr,
       "AtmAddr": AtmAddr,
       "UpcMethod": UpcMethod,
       "ciscoAtmIfMIB": ciscoAtmIfMIB,
       "ciscoAtmIfMIBNotifications": ciscoAtmIfMIBNotifications,
       "ciscoAtmIfEvent": ciscoAtmIfEvent,
       "ciscoAtmIfMIBObjects": ciscoAtmIfMIBObjects,
       "ciscoAtmIfTable": ciscoAtmIfTable,
       "ciscoAtmIfEntry": ciscoAtmIfEntry,
       "ciscoAtmIfType": ciscoAtmIfType,
       "ciscoAtmIfSide": ciscoAtmIfSide,
       "ciscoAtmIfUniType": ciscoAtmIfUniType,
       "ciscoAtmIfPVPs": ciscoAtmIfPVPs,
       "ciscoAtmIfPVCs": ciscoAtmIfPVCs,
       "ciscoAtmIfActiveSVPs": ciscoAtmIfActiveSVPs,
       "ciscoAtmIfActiveSVCs": ciscoAtmIfActiveSVCs,
       "ciscoAtmIfTotalConnections": ciscoAtmIfTotalConnections,
       "ciscoAtmIfConfVplIf": ciscoAtmIfConfVplIf,
       "ciscoAtmIfPortType": ciscoAtmIfPortType,
       "ciscoAtmIfXmitLed": ciscoAtmIfXmitLed,
       "ciscoAtmIfRecvLed": ciscoAtmIfRecvLed,
       "ciscoAtmIfXmitCells": ciscoAtmIfXmitCells,
       "ciscoAtmIfRecvCells": ciscoAtmIfRecvCells,
       "ciscoAtmIfSvcMinVci": ciscoAtmIfSvcMinVci,
       "ciscoAtmIfIlmiConfiguration": ciscoAtmIfIlmiConfiguration,
       "ciscoAtmIfIlmiAddressRegistration": ciscoAtmIfIlmiAddressRegistration,
       "ciscoAtmIfIlmiAutoConfiguration": ciscoAtmIfIlmiAutoConfiguration,
       "ciscoAtmIfIlmiKeepAlive": ciscoAtmIfIlmiKeepAlive,
       "ciscoAtmIfSoftVcDestAddress": ciscoAtmIfSoftVcDestAddress,
       "ciscoAtmIfUniSignallingVersion": ciscoAtmIfUniSignallingVersion,
       "ciscoAtmIfSvcUpcIntent": ciscoAtmIfSvcUpcIntent,
       "ciscoAtmIfAddressType": ciscoAtmIfAddressType,
       "ciscoAtmIfAddress": ciscoAtmIfAddress,
       "ciscoAtmIfWellKnownVcMode": ciscoAtmIfWellKnownVcMode,
       "ciscoAtmIfSignallingAdminStatus": ciscoAtmIfSignallingAdminStatus,
       "ciscoAtmIfCdLed": ciscoAtmIfCdLed,
       "ciscoAtmIfIlmiAccessFilter": ciscoAtmIfIlmiAccessFilter,
       "ciscoAtmIfConfigAESA": ciscoAtmIfConfigAESA,
       "ciscoAtmIfDerivedAESA": ciscoAtmIfDerivedAESA,
       "ciscoAtmIfE164Address": ciscoAtmIfE164Address,
       "ciscoAtmIfE164AutoConversionOnly": ciscoAtmIfE164AutoConversionOnly,
       "ciscoAtmIfRxCellUpcViolations": ciscoAtmIfRxCellUpcViolations,
       "ciscoAtmIfRxCellDiscards": ciscoAtmIfRxCellDiscards,
       "ciscoAtmIfIlmiFSMState": ciscoAtmIfIlmiFSMState,
       "ciscoAtmIfIlmiUpDownChanges": ciscoAtmIfIlmiUpDownChanges,
       "ciscoAtmIfSscopFSMState": ciscoAtmIfSscopFSMState,
       "ciscoAtmIfSscopUpDownChanges": ciscoAtmIfSscopUpDownChanges,
       "ciscoAtmIfSvcUpcIntentCbr": ciscoAtmIfSvcUpcIntentCbr,
       "ciscoAtmIfSvcUpcIntentVbrRt": ciscoAtmIfSvcUpcIntentVbrRt,
       "ciscoAtmIfSvcUpcIntentVbrNrt": ciscoAtmIfSvcUpcIntentVbrNrt,
       "ciscoAtmIfSvcUpcIntentAbr": ciscoAtmIfSvcUpcIntentAbr,
       "ciscoAtmIfSvcUpcIntentUbr": ciscoAtmIfSvcUpcIntentUbr,
       "ciscoAtmIfIlmiAccessGlobalDefaultFilter": ciscoAtmIfIlmiAccessGlobalDefaultFilter,
       "ciscoAtmIfNotifsEnabled": ciscoAtmIfNotifsEnabled,
       "ciscoAtmIfMIBConformance": ciscoAtmIfMIBConformance,
       "ciscoAtmIfMIBCompliances": ciscoAtmIfMIBCompliances,
       "ciscoAtmIfMIBCompliance": ciscoAtmIfMIBCompliance,
       "ciscoAtmIfMIBCompliance2": ciscoAtmIfMIBCompliance2,
       "ciscoAtmIfMIBCompliance3": ciscoAtmIfMIBCompliance3,
       "ciscoAtmIfMIBCompliance4": ciscoAtmIfMIBCompliance4,
       "ciscoAtmIfMIBCompliance5": ciscoAtmIfMIBCompliance5,
       "ciscoAtmIfMIBCompliance6": ciscoAtmIfMIBCompliance6,
       "ciscoAtmIfMIBCompliance7": ciscoAtmIfMIBCompliance7,
       "ciscoAtmIfMIBCompliance8": ciscoAtmIfMIBCompliance8,
       "ciscoAtmIfMIBGroups": ciscoAtmIfMIBGroups,
       "ciscoAtmIfMIBGroup": ciscoAtmIfMIBGroup,
       "ciscoAtmIfMIBGroup2": ciscoAtmIfMIBGroup2,
       "ciscoAtmIfMIBGroup3": ciscoAtmIfMIBGroup3,
       "ciscoAtmIfMIBGroup4": ciscoAtmIfMIBGroup4,
       "ciscoAtmIfMIBGroup5": ciscoAtmIfMIBGroup5,
       "ciscoAtmIfMIBGroup6": ciscoAtmIfMIBGroup6,
       "ciscoAtmIfMIBGroup7": ciscoAtmIfMIBGroup7,
       "ciscoAtmIfMIBGroup8": ciscoAtmIfMIBGroup8,
       "ciscoAtmIfMIBGroup9": ciscoAtmIfMIBGroup9,
       "ciscoAtmIfMIBGroup10": ciscoAtmIfMIBGroup10,
       "ciscoAtmIfNotifyGroup": ciscoAtmIfNotifyGroup}
)
